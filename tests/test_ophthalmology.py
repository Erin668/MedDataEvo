import json
import unittest
from pathlib import Path


def lines(name):
    return [
        json.loads(s)
        for s in Path("data/exports/ophthalmology_" + name + ".jsonl")
        .read_text(encoding="utf8")
        .splitlines()
    ]


class EyeReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = lines("verified")
        cls.names = {r["name"]: r for r in cls.rows}
        cls.stats = json.loads(
            Path("analysis/ophthalmology/statistics.json").read_bytes()
        )

    def test_preservation_and_scope(self):
        raw = {
            s["upstream_record_id"]: s
            for row in self.rows
            for s in row["original_records"]
        }
        self.assertEqual(len(raw), self.stats["source_rows"])
        for s in json.loads(Path("data/processed/evidence.json").read_bytes()):
            x = s["original_metadata"]
            if isinstance(x, dict) and (
                x["section"].endswith("OCT")
                or x["section"] == "Fundus Photography"
                or s["upstream_record_id"] in raw
            ):
                self.assertEqual(raw[s["upstream_record_id"]], s)

    def test_no_elevation(self):
        for r in self.rows:
            self.assertEqual(r["verified_fields"].keys(), r["field_evidence"].keys())
            if r["status"] == "unresolved":
                self.assertFalse(r["verified_fields"])
            for urls in r["field_evidence"].values():
                self.assertTrue(
                    urls and all(u.startswith(("http://", "https://")) for u in urls)
                )
            self.assertIn(
                "Ophthalmology screening",
                Path("dataset-cards/" + r["release_id"] + ".md").read_text(
                    encoding="utf8"
                ),
            )

    def test_denominators(self):
        dr = self.names["DRAC22"]
        self.assertEqual(dr["verified_fields"]["number_of_images"], 1103)
        self.assertEqual([a["count"] for a in dr["task_records"]], [174, 1103, 997])
        self.assertEqual(
            self.names["RETOUCH"]["verified_fields"]["number_of_volumes"], 112
        )
        self.assertNotIn("number_of_images", self.names["RETOUCH"]["verified_fields"])
        self.assertEqual(
            self.names["DeepDR-Task1"]["verified_fields"]["disease"],
            ["Diabetic retinopathy"],
        )
        self.assertEqual(
            self.names["DeepDR-Task1"]["original_records"][0]["original_metadata"][
                "diseases"
            ],
            "Breast Cancer",
        )

    def test_edges(self):
        ids = {r["release_id"] for r in self.rows}
        self.assertEqual(len(ids), len(self.rows))
        for e in lines("lineage"):
            self.assertIn(e["from_release"], ids)
            self.assertIn(e["to_release"], ids)
            self.assertTrue(e["source_url"].startswith("http"))
        self.assertEqual(
            self.names["RITE"]["lineage"][0]["to_release"],
            self.names["DRIVE"]["release_id"],
        )
