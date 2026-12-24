import unittest
import json
from pathlib import Path
from collections import Counter


def read(path):
    return json.loads(Path(path).read_bytes())


class ChestRadiography(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [
            json.loads(l)
            for l in Path("data/exports/chest_xray_verified.jsonl")
            .read_bytes()
            .splitlines()
        ]
        cls.by_name = {r["name"]: r for r in cls.rows}
        cls.stats = read("analysis/chest_xray/statistics.json")

    def test_complete_screen(self):
        refs = {
            e["upstream_record_id"]: e for r in self.rows for e in r["original_records"]
        }
        self.assertEqual(len(refs), self.stats["source_rows"])
        self.assertEqual(
            self.stats["source_rows"],
            self.stats["registered_rows"] + self.stats["imported_rows"],
        )
        for e in read("data/processed/evidence.json"):
            a = e["original_metadata"]
            if isinstance(a, dict) and (
                a["section"].strip() == "X-ray Datasets"
                or a["name"]
                in (
                    "VinDr-PCXR",
                    "VinDr-CXR",
                    "LIDC-IDRI",
                    "BIMCV COVID-19+",
                    "COVID-19-NY-SBU",
                )
            ):
                self.assertEqual(refs[e["upstream_record_id"]], e)
        self.assertEqual(len(set(r["release_id"] for r in self.rows)), len(self.rows))

    def test_provenance(self):
        releases = {r["release_id"]: r for r in read("data/processed/release.json")}
        import sys

        sys.path.insert(0, str(Path("scripts").resolve()))
        from curation import core

        self.assertEqual(
            sum(r["status"] == "fully_verified" for r in self.rows),
            self.stats["fully_verified"],
        )
        for r in self.rows:
            self.assertEqual(set(r["field_evidence"]), set(r["verified_fields"]))
            for urls in r["field_evidence"].values():
                self.assertTrue(urls and set(urls) <= set(r["source_urls"]))
            for o in r.get("observations", []):
                self.assertIn(o["url"], r["source_urls"])
            for e in r["lineage"]:
                self.assertIn(e["source_url"], r["source_urls"])
            for t in r["task_records"]:
                self.assertTrue(t["task_id"])
            if r["status"] == "fully_verified":
                release = releases[r["release_id"]]
                self.assertEqual(release["verification_status"], "verified")
                for field in core:
                    self.assertEqual(
                        release["field_level_provenance"][field]["status"],
                        "verified_present",
                    )
                    self.assertIn(field, r["verified_fields"])
            elif r["status"] != "partial":
                self.assertFalse(r["verified_fields"])
        self.assertEqual(
            Counter(r["status"] for r in self.rows)["partial"], self.stats["partial"]
        )

    def test_units_and_releases(self):
        fields = lambda n: self.by_name[n]["verified_fields"]
        self.assertEqual(fields("MIMIC-CXR v2.0.0")["number_of_patients"], 65379)
        self.assertEqual(fields("NIH Chest X-ray 14")["number_of_images"], 112120)
        self.assertEqual(fields("CheXpert")["number_of_images"], 224316)
        self.assertNotIn("number_of_images", fields("CheXpert Plus"))
        self.assertEqual(fields("PadChest")["number_of_images"], 160868)
        self.assertNotIn("number_of_images", fields("PadChest-GR"))
        self.assertNotIn("number_of_images", fields("LIDC-IDRI"))
        for n, num, year in [
            ("CheXmask", 676803, 2023),
            ("CheXmask v1.0.0", 657566, 2025),
        ]:
            self.assertNotIn("number_of_images", fields(n))
            self.assertEqual(fields(n)["release_year"], year)
            self.assertEqual(self.by_name[n]["observations"][0]["count"], num)
        self.assertNotEqual(
            fields("CheXmask")["licence"], fields("CheXmask v1.0.0")["licence"]
        )
        self.assertEqual(len(self.by_name["CXR-LT"]["task_records"]), 3)
        counts = self.by_name["ICG-CXR"]["observations"]
        self.assertEqual(counts[0]["count"], sum(x["count"] for x in counts[1:]))

    def test_shared_graph_inputs(self):
        all_graph = read("data/exports/evolution/all.json")
        chest = read("data/exports/evolution/chest.json")
        g = {n["id"]: n for n in all_graph["nodes"]}
        self.assertEqual(len(g), len(all_graph["nodes"]))
        for n in chest["nodes"]:
            self.assertEqual(n, g[n["id"]])
            self.assertIn(n["inventory_release"], {r["release_id"] for r in self.rows})
        self.assertEqual(
            {e["source"] for e in chest["edges"] if e["target"] == "132"},
            {"cx", "plus"},
        )
        self.assertEqual(
            {e["source"] for e in chest["edges"] if e["target"] == "chexmask"},
            {"jpg", "463", "97", "pad", "nih8"},
        )
        self.assertFalse(
            any(e["source"] == "cx" and e["target"] == "jpg" for e in chest["edges"])
        )
