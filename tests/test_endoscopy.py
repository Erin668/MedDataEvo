import json
import unittest
from pathlib import Path


class EndoscopyReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [
            json.loads(line)
            for line in Path("data/exports/endoscopy_verified.jsonl")
            .read_bytes()
            .splitlines()
        ]
        cls.index = {r["name"]: r for r in cls.rows}
        cls.stats = json.loads(Path("analysis/endoscopy/statistics.json").read_bytes())

    def test_scope_and_original_records(self):
        rows = {
            s["upstream_record_id"]: s for r in self.rows for s in r["original_records"]
        }
        self.assertEqual(len(rows), self.stats["source_rows"])
        self.assertEqual(
            len({r["release_id"] for r in self.rows}), self.stats["screened"]
        )
        for s in json.loads(Path("data/processed/evidence.json").read_bytes()):
            raw = s["original_metadata"]
            if isinstance(raw, dict) and raw["section"].replace(
                "\u200d", ""
            ).strip() in ("Endoscopy", "Video Datasets"):
                self.assertEqual(s, rows[s["upstream_record_id"]])
        self.assertEqual(
            self.index["KvasirCapsule-SEG"]["verified_fields"]["imaging_modality"],
            ["Capsule endoscopy"],
        )
        self.assertEqual(self.index["EchoNet-Dynamic"]["status"], "excluded")

    def test_traceability(self):
        for r in self.rows:
            self.assertEqual(set(r["verified_fields"]), set(r["field_evidence"]))
            for urls in r["field_evidence"].values():
                self.assertTrue(urls and set(urls) <= set(r["source_urls"]))
            for task in r["task_records"]:
                self.assertTrue(task["task_id"])
                self.assertIn(task["source_url"], r["source_urls"])
            for obs in r.get("observations", []):
                self.assertIn(obs["url"], r["source_urls"])
            for e in r["lineage"]:
                self.assertEqual(e["from_release"], r["release_id"])
                self.assertIn(e["source_url"], r["source_urls"])

    def test_units_and_overlap(self):
        sun = self.index["SUN-SEG"]
        self.assertEqual(
            sum(x["count"] for x in sun["observations"]),
            sun["verified_fields"]["number_of_frames"],
        )
        scope = self.index["Endoscapes2023"]
        self.assertEqual(len(scope["task_records"]), 3)
        self.assertNotIn("number_of_frames", scope["verified_fields"])
        self.assertEqual(
            {
                e["to_release"]
                for e in scope["lineage"]
                if e["relation"] == "overlaps_with"
            },
            {self.index[n]["release_id"] for n in ("Cholec80", "CholecT50")},
        )
        qa = self.index["ColonVQA"]["verified_fields"]
        self.assertEqual(
            (qa["number_of_images"], qa["number_of_qa_pairs"]), (212742, 1100786)
        )

    def test_uncertain_identity(self):
        self.assertFalse(self.index["CVC-EndoSceneStill"]["verified_fields"])
        self.assertEqual(
            self.index["EndoVis 2022 - P2ILF 3D-CT"]["status"], "component_only"
        )
