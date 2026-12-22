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
            for k in ["release", "dataset", "task", "evidence", "relationship"]
        }
        cls.rows = cls.t["release"]
        cls.stats = read("data/processed/statistics.json")

    def test_preservation(self):
        snapshot()
        entries = self.t["evidence"]
        raw = read("data/raw/datasets.json")
        self.assertEqual([e["original_metadata"] for e in entries[: len(raw)]], raw)
        for e in entries:
            file = (
                "README.md"
                if isinstance(e["original_metadata"], str)
                else "datasets.json"
            )
            if not hasattr(self, file):
                setattr(
                    self, file, Path("data/raw", file).read_text("utf8").splitlines()
                )
            line = getattr(self, file)[int(e["location"][2:]) - 1]
            self.assertEqual(
                line if file == "README.md" else line.strip(),
                e["original_metadata"] if file == "README.md" else "{",
            )
        self.assertCountEqual(
            [i for r in self.rows for i in r["upstream_record_id"]],
            [e["upstream_record_id"] for e in entries],
        )

    def test_matching(self):
        pairs = read("data/review/reconciliation.json")
        self.assertEqual(len(pairs), 1152)
        self.assertTrue(
            all(p["json"] and p["readme"] and not p["differences"] for p in pairs)
        )
        self.assertEqual(sum(p["invalid_label"] for p in pairs), 1)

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

    def test_duplicates(self):
        counts = Counter(
            e["release_id"]
            for e in self.t["evidence"]
            if isinstance(e["original_metadata"], dict)
        )
        self.assertEqual(sum(n - 1 for n in counts.values()), 28)
        self.assertEqual(
            {i for i, n in counts.items() if n > 1},
            set(read("data/review/duplicates.json")["exact"]),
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
        self.assertFalse(
            any(
                "B12" in r["supervision"] or "B15" in r["supervision"]
                for r in self.rows
            )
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

    def test_missing(self):
        self.assertEqual(sum(r["release_year"] is None for r in self.rows), 31)
        for r in self.rows:
            if "B4" in r["supervision"]:
                self.assertTrue(
                    r["field_level_provenance"]["supervision"]["source"].startswith(
                        "https://"
                    )
                )
            self.assertIsNone(r["number_of_patients"])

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
        self.assertEqual(len(list(Path("dataset-cards").glob("*.md"))), len(self.rows))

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
