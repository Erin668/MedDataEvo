"""Independent validation of eligibility, denominators and task scoping."""

import csv
import json
from pathlib import Path
import unittest
from collections import Counter
import sys

sys.path.insert(0, str(Path("scripts").resolve()))
from phase3a import AXES, chronology


def rows(name):
    with open("data/exports/" + name + ".csv", encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def read(p):
    return json.loads(Path(p + ".json").read_bytes())


class EvolutionAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = {r["release_id"]: r for r in read("data/processed/evolution_metadata")}
        cls.gaps = rows("phase3a_gap_audit")
        cls.evidence = {c["evidence_id"]: c for c in read("data/verified/claims")}
        cls.stats = read("analysis/phase3a/statistics")

    def test_intersections_and_missingness(self):
        prior = read("data/verified/phase3a_baseline")
        self.assertEqual(sum(s.startswith("111") for s in prior["flags"].values()), 27)
        ready = {r["release_id"]: r for r in rows("analysis_readiness")}
        self.assertCountEqual([r["release_id"] for r in self.gaps], list(ready))
        self.assertEqual(set(prior["flags"]), set(ready))
        for r in self.gaps:
            for k in AXES:
                self.assertEqual(
                    bool(json.loads(r[k + "_gaps"])),
                    ready[r["release_id"]][k + "_ready"] == "False",
                )
        counts = Counter(r["core_pattern"] for r in self.gaps)
        self.assertEqual(counts["111"], self.stats["after"]["all_three"])
        for x in rows("three_axis_coverage"):
            if x["dimension"] == "intersection":
                self.assertEqual(counts[x["stratum"]], int(x["inventory"]))
        self.assertEqual(
            {r["release_id"] for r in rows("evolution_ready_releases")},
            {
                rid
                for rid, r in ready.items()
                if r["evolution_analysis_ready"] == "True"
            },
        )

    def test_task_specificity(self):
        samples = rows("phase3a_task_audit")
        original = [
            t["task_id"]
            for t in read("data/processed/task")
            if t["status"] == "original"
        ]
        self.assertCountEqual(original, [x["task_id"] for x in samples])
        kits = {
            x["objective"]: json.loads(x["output_components"])
            for x in samples
            if x["dataset_name"] == "KiTS19"
        }
        self.assertEqual(
            kits,
            {
                "Kidney segmentation": ["Kidney mask"],
                "Tumour segmentation": ["Tumour mask"],
            },
        )
        for x in samples:
            if x["representation_status"] == "unknown":
                self.assertEqual(json.loads(x["output_components"]), [])
                self.assertEqual(x["eligible_for_representation"], "False")
        for x in rows("evolution_ready_tasks"):
            self.assertTrue(
                json.loads(x["input_components"]) and json.loads(x["output_components"])
            )
            self.assertIn(x["representation_status"], ["direct", "derived"])
            ids = json.loads(x["evidence_ids"])
            self.assertTrue(ids)
            for eid in ids:
                self.assertEqual(self.evidence[eid]["target_id"], x["release_id"])

    def test_dates_and_provenance(self):
        r = dict(
            release_id="test",
            publication_year=2016,
            data_collection_period="2000–2010",
            field_level_provenance={
                k: dict(evidence_id="e")
                for k in ["publication_year", "data_collection_period"]
            },
        )
        evidence = {
            "e": dict(
                target_id="test",
                source_url="https://example.org",
                verified_at="2026-12-24",
                evidence_description="Study",
            )
        }
        self.assertIsNone(
            chronology(r, set(r["field_level_provenance"]), {}, evidence)[
                "first_documented_availability"
            ]
        )
        for rid, r in self.db.items():
            for event in r["date_events"]:
                c = self.evidence[event["evidence_id"]]
                self.assertEqual(
                    (rid, event["source"], event["verified_at"]),
                    (c["target_id"], c["source_url"], c["verified_at"]),
                )
        lits = next(x for x in self.db.values() if x["dataset_name"] == "LiTS")
        self.assertEqual(lits["first_documented_availability"], 2016)

    def test_queue(self):
        queue = rows("phase3a_verification_queue")
        self.assertEqual(
            [int(x["priority"]) for x in queue], list(range(1, len(queue) + 1))
        )
        self.assertCountEqual(
            [x["release_id"] for x in queue],
            [x["release_id"] for x in rows("remaining_evidence_gaps")],
        )
        self.assertTrue(all(x["reason"] and x["next_investigation"] for x in queue))
        self.assertTrue(
            {x["release_id"] for x in self.gaps if x["core_pattern"] != "111"}
            <= {x["release_id"] for x in queue}
        )

    def test_availability_and_version_scope(self):
        by_name = {r["dataset_name"]: r for r in self.db.values()}
        mimic = by_name["MIMIC-CXR v2.0.0"]
        self.assertEqual(mimic["first_documented_availability"], 2019)
        self.assertIn("collection", {d["kind"] for d in mimic["date_events"]})
        mri = by_name["TotalSegmentator MRI"]
        self.assertIn("major update", {d["kind"] for d in mri["date_events"]})
        self.assertIsNone(mri["first_documented_availability"])
        self.assertEqual(
            sum(
                x["all_three"] and bool(x["first_documented_availability"])
                for x in self.db.values()
            ),
            self.stats["joint_dated"],
        )
