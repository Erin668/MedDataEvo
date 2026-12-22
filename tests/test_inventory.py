import csv
import hashlib
import re
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, "scripts")
from pipeline import read, snapshot, uid, validate, vocab, schema, Draft202012Validator


class Inventory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = {
            k: read("data/processed/" + k + ".json")
            for k in [
                "release",
                "dataset",
                "task",
                "evidence",
                "relationship",
                "family",
            ]
        }
        cls.rows = cls.t["release"]
        cls.stats = read("data/processed/statistics.json")

    def test_ids(self):
        self.assertEqual(uid("r", dict(a=1, b=2)), uid("r", dict(b=2, a=1)))
        self.assertNotEqual(uid("f", "a"), uid("d", "a"))
        self.assertCountEqual(
            [i for d in self.t["dataset"] for i in d["releases"]],
            [r["release_id"] for r in self.rows],
        )

    def test_validation(self):
        validate(self.t)
        self.assertFalse(
            Draft202012Validator(schema("release")).is_valid(
                dict(self.rows[0], number_of_images=-1)
            )
        )

    def test_taxonomy(self):
        for name, prefix, n in [
            ("representations", "A", 13),
            ("supervision", "B", 18),
            ("capabilities", "C", 21),
        ]:
            self.assertEqual(
                set(vocab(name)), {prefix + str(i) for i in range(1, n + 1)}
            )

    def test_relationships(self):
        nodes = {d["dataset_id"] for d in self.t["dataset"]}
        for e in self.t["relationship"]:
            self.assertTrue({e["source_dataset_id"], e["target_dataset_id"]} <= nodes)
            self.assertEqual(e["verification_status"], "verified")
        subsets = {s["subset_id"] for s in read("data/processed/subsets.json")}
        self.assertTrue(
            all(
                t["subset_id"] is None or t["subset_id"] in subsets
                for t in self.t["task"]
            )
        )

    def test_statistics(self):
        with open("analysis/temporal_trends/releases.csv") as f:
            counts = {
                int(x["release_year"]): int(x["release_count"])
                for x in csv.DictReader(f)
            }
        self.assertEqual(
            counts, Counter(r["release_year"] for r in self.rows if r["release_year"])
        )
        self.assertEqual(self.stats["releases"], len(self.rows))
        self.assertTrue(
            all(
                Path("dataset-cards", r["release_id"] + ".md").is_file()
                for r in self.rows
            )
        )
        self.assertEqual(len(self.t["family"]), self.stats["families"])
        self.assertEqual(
            sum(self.stats["release_status_counts"].values()), len(self.rows)
        )
        for metrics in read("data/processed/coverage.json").values():
            self.assertEqual(sum(v["count"] for v in metrics.values()), len(self.rows))

    def test_navigation(self):
        seen = set()
        for p in Path(".").rglob("*.md"):
            if "raw" in p.parts or ".venv" in p.parts:
                continue
            for url in re.findall(r"\]\(([^)]+)\)", p.read_text("utf8")):
                if url.startswith(("https://", "http://", "#")):
                    continue
                q = p.parent / url.split("#")[0]
                if q not in seen:
                    self.assertTrue(q.exists(), (p, q))
                    seen.add(q)

    def test_rebuild(self):
        def digest():
            return {
                p: hashlib.sha256(p.read_bytes()).digest()
                for folder in [
                    "analysis",
                    "data",
                    "dataset-cards",
                    "browse",
                    "timeline",
                    "lineage",
                    "assets",
                    "docs",
                    "README.md",
                    "PROJECT_STATUS.md",
                ]
                for p in (
                    [Path(folder)]
                    if Path(folder).is_file()
                    else Path(folder).rglob("*")
                )
                if p.is_file()
            }

        before = digest()
        subprocess.run([sys.executable, "scripts/pipeline.py"], check=True)
        self.assertEqual(before, digest())

    def test_family_foreign_keys(self):
        member = {i: f["family_id"] for f in self.t["family"] for i in f["members"]}
        self.assertEqual(
            member, {d["dataset_id"]: d["dataset_family_id"] for d in self.t["dataset"]}
        )

    def test_evidence_references(self):
        from curation import assertions

        claims = assertions(read("data/verified/claims.json"))
        for x in read("data/processed/assertions.json"):
            self.assertIn((x["scope"], x["target_id"]), claims)
            for field in x["fields"].values():
                self.assertTrue(field["history"])
        self.assertEqual(len(claims), len(read("data/processed/assertions.json")))
