"""Cross-check release-level screening against the independent source tables."""

import csv
import json
import unittest
from pathlib import Path


def rows(name):
    with Path("data/exports", name + ".csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        return list(csv.DictReader(stream))


class Screening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.releases = {
            r["release_id"]: r
            for r in json.loads(Path("data/processed/release.json").read_bytes())
        }
        cls.audit = [
            json.loads(line)
            for line in Path("data/exports/phase2_screening.jsonl")
            .read_text(encoding="utf8")
            .splitlines()
        ]
        cls.stats = json.loads(Path("analysis/phase2/statistics.json").read_bytes())

    def test_union(self):
        ledger = rows("global_screening_ledger")
        self.assertCountEqual([r["release_id"] for r in ledger], list(self.releases))
        self.assertCountEqual(
            [r["release_id"] for r in self.audit], list(self.releases)
        )
        self.assertTrue(all(r["review"] and r["screened"] == "True" for r in ledger))
        outside = rows("outside_six")
        self.assertCountEqual(
            [r["release_id"] for r in outside],
            [r["release_id"] for r in ledger if r["screened_in_six"] == "False"],
        )
        self.assertEqual(len(outside), 300)
        self.assertEqual(sum(r["screened_in_eight"] == "False" for r in ledger), 33)

    def test_evidence(self):
        claims = {
            c["evidence_id"]: c
            for c in json.loads(Path("data/verified/claims.json").read_bytes())
        }
        for r in self.audit:
            for k in r["claim_ids"]:
                c = claims[k]
                self.assertEqual(c["target_id"], r["release_id"])
                self.assertIn(c["source_url"], r["inspected"])
                self.assertTrue(c["verified_at"])
            for n in r.get("counts", []):
                self.assertGreater(n["count"], 0)
                self.assertTrue(n["scope"] and n["unit"] and n["verified_at"])
                self.assertIn(n["source"], r["inspected"])

    def test_backlog_and_readiness(self):
        ready = {r["release_id"]: r for r in rows("analysis_readiness")}
        queue = rows("verification_backlog")
        self.assertCountEqual(
            [r["release_id"] for r in queue],
            [
                r["release_id"]
                for r in self.audit
                if r["open_fields"] or r["outcome"] != "fully verified"
            ],
        )
        for r in self.audit:
            rid = r["release_id"]
            self.assertEqual(
                r["outcome"] == "fully verified",
                self.releases[rid]["verification_status"] == "verified",
            )
            self.assertEqual(len(r["eligibility"]), 5)
            for axis, value in r["eligibility"].items():
                self.assertEqual(value, ready[rid][axis + "_ready"] == "True")
        self.assertEqual(len(queue), self.stats["backlog"])
        self.assertEqual(
            sum(bool(r["claim_ids"]) for r in self.audit), self.stats["enriched"]
        )
