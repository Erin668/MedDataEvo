import json
import unittest
from pathlib import Path


class BrainMRI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [
            json.loads(line)
            for line in Path("data/exports/brain_mri_verified.jsonl")
            .read_bytes()
            .splitlines()
        ]

    def record(self, name):
        return next(
            r for r in self.rows if r["name"] == name and r["status"] == "partial"
        )

    def test_inventory_and_field_provenance(self):
        imported = json.loads(Path("data/processed/evidence.json").read_bytes())
        expected = {
            e["upstream_record_id"]
            for e in imported
            if isinstance(e["original_metadata"], dict)
            and e["original_metadata"].get("section")
            in {"MRI Datasets", "3D MR Datasets"}
        }
        covered = set()
        for row in self.rows:
            covered.update(e["upstream_record_id"] for e in row["original_records"])
            self.assertEqual(set(row["verified_fields"]), set(row["field_evidence"]))
            for urls in row["field_evidence"].values():
                self.assertTrue(urls and set(urls) <= set(row["source_urls"]))
            if row["status"] in {"excluded", "component_only", "unresolved"}:
                self.assertFalse(row["verified_fields"])
        self.assertTrue(expected and expected <= covered)
        self.assertEqual(len(self.rows), len({r["release_id"] for r in self.rows}))

    def test_denominators(self):
        for name, counts in [
            ("OASIS-2", {150, 373}),
            ("Human Connectome Project (HCP)", {1206, 1113, 184, 46}),
            ("MPI-Leipzig Mind-Brain-Body", {227, 318}),
        ]:
            r = self.record(name)
            self.assertEqual({v["count"] for v in r["observations"]}, counts)
            self.assertNotIn("number_of_patients", r["verified_fields"])
        self.assertNotIn(
            "number_of_images", self.record("IXI Dataset")["verified_fields"]
        )

    def test_task_scope(self):
        for year, count in [(2018, 2), (2019, 3), (2020, 3), (2021, 2)]:
            r = self.record("BraTS " + str(year))
            self.assertEqual(len({t["task_id"] for t in r["task_records"]}), count)
            self.assertNotIn("number_of_patients", r["verified_fields"])

    def test_no_inferred_sequence(self):
        doc = json.loads(Path("data/exports/evolution/brain.json").read_bytes())
        names = {n["id"]: n["name"] for n in doc["nodes"]}
        pairs = {(names[e["source"]], names[e["target"]]): e for e in doc["edges"]}
        self.assertIn(("ADNI", "TADPOLE"), pairs)
        self.assertIn(("IXI", "IXITiny"), pairs)
        self.assertNotIn(("OASIS-1", "OASIS-2"), pairs)
        self.assertNotIn(("BraTS 2020", "BraTS 2021"), pairs)
        self.assertEqual(
            sum("Format conversion" in e["types"] for e in pairs.values()), 2
        )
