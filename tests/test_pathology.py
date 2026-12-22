import json
import unittest
from collections import Counter
from pathlib import Path


def load(path):
    return json.loads(Path(path).read_bytes())


def rows(suffix):
    return [
        json.loads(line)
        for line in Path(f"data/exports/pathology_{suffix}.jsonl")
        .read_bytes()
        .splitlines()
    ]


class PathologyReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = rows("verified")
        cls.index = {r["name"]: r for r in cls.rows}
        cls.stats = load("analysis/pathology/statistics.json")

    def test_inventory_and_preservation(self):
        source = {
            s["upstream_record_id"]: s for r in self.rows for s in r["original_records"]
        }
        self.assertEqual(len(source), self.stats["source_rows"])
        self.assertEqual(
            len({r["release_id"] for r in self.rows}), self.stats["screened"]
        )
        for s in load("data/processed/evidence.json"):
            raw = s["original_metadata"]
            if isinstance(raw, dict) and (
                raw["section"] in ["Histopathology", "Microscopy"]
                or s["upstream_record_id"] in source
            ):
                self.assertEqual(source[s["upstream_record_id"]], s)
        for name in [
            "MITOS-ATYPIA-14",
            "UPENN-GBM",
            "PCa Bx 3Dpathology",
            "PBC_dataset_normal_DIB",
        ]:
            self.assertIn(name, self.index)

    def test_evidence_boundaries(self):
        status = Counter(r["status"] for r in self.rows)
        for name, count in status.items():
            self.assertEqual(count, self.stats[name])
        for row in self.rows:
            self.assertEqual(
                row["verified_fields"].keys(), row["field_evidence"].keys()
            )
            if row["status"] in ("unresolved", "component_only"):
                self.assertFalse(row["verified_fields"])
            for urls in row["field_evidence"].values():
                self.assertTrue(
                    urls
                    and all(url.startswith(("https://", "http://")) for url in urls)
                )
            if row.get("verified_component"):
                self.assertIn(row["verified_component"]["url"], row["source_urls"])
            self.assertIn(
                "Pathology screening",
                Path("dataset-cards", row["release_id"] + ".md").read_text("utf8"),
            )

    def test_cohorts(self):
        c = [
            self.index[n]["verified_component"]
            for n in ["PANDA_radboud", "PANDA_karolinska", "PANDA"]
        ]
        for unit in ["biopsies", "cases"]:
            self.assertEqual(c[0][unit] + c[1][unit], c[2][unit])
        for i in range(1, 7):
            b = self.index["BCNB Task-" + str(i)]
            self.assertEqual(b["verified_fields"]["disease"], ["Breast cancer"])
            self.assertEqual(b["verified_component"]["patients"], 1058)
            self.assertNotIn("number_of_patients", b["verified_fields"])
        self.assertEqual(
            self.index["BCNB Task-1"]["original_records"][0]["original_metadata"][
                "diseases"
            ],
            "Leukemia",
        )
        self.assertNotIn(
            "number_of_images", self.index["BreakHis (40x)"]["verified_fields"]
        )

    def test_units(self):
        vqa = self.index["PathologyVQA"]["verified_fields"]
        self.assertEqual(
            (vqa["number_of_images"], vqa["number_of_qa_pairs"]), (4998, 32799)
        )
        self.assertEqual(
            self.index["MoNuSeg"]["verified_fields"]["number_of_images"], 44
        )
        self.assertEqual(
            self.index["MoNuSAC2020"]["verified_component"]["nuclear_boundaries"], 31000
        )
        self.assertEqual(
            self.index["ICIAR 2018 (WSI)"]["verified_fields"]["number_of_images"], 30
        )
        self.assertEqual(
            self.index["ICIAR 2018 (Microscopy)"]["verified_fields"][
                "number_of_images"
            ],
            400,
        )
        self.assertEqual(self.index["UPENN-GBM"]["verified_component"]["subjects"], 34)
        self.assertNotIn("number_of_patients", self.index["CATCH"]["verified_fields"])

    def test_lineage(self):
        ids = {r["release_id"] for r in self.rows}
        for e in rows("lineage"):
            self.assertIn(e["from_release"], ids)
            if e["to_release"]:
                self.assertIn(e["to_release"], ids)
                self.assertNotEqual(e["from_release"], e["to_release"])
            else:
                self.assertTrue(e["source_collection"])
        tiger = self.index["TIGER-wsirois"]["lineage"]
        self.assertEqual(sum(e["relation"] == "derived_from" for e in tiger), 2)

    def test_source_conflicts_and_counts(self):
        for name in ["C-NMC 2019", "Ovarian Bevacizumab Response"]:
            row = self.index[name]
            self.assertNotIn("number_of_images", row["verified_fields"])
            self.assertNotEqual(
                sum(s["count"] for s in row["observations"]),
                row["verified_component"]["images"],
            )
        for row in self.rows:
            for o in row.get("observations", []):
                self.assertIn(o["url"], row["source_urls"])
        self.assertEqual(
            sum(
                o["count"]
                for o in self.index["Cervix93 Cytology"]["observations"]
                if o["unit"] == "points"
            ),
            2705,
        )
