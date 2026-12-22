"""Frozen checks only for the original Project Imaging-X inventory."""

from pathlib import Path
import sys, unittest, json
from collections import Counter

sys.path.insert(0, "scripts")
from pipeline import read, snapshot, uid, columns


class PinnedSnapshot(unittest.TestCase):
    def setUp(self):
        base = snapshot()
        self.raw = read("data/raw/datasets.json")
        self.entries = [
            e
            for e in read("data/processed/evidence.json")
            if e["upstream_url"].startswith(base)
        ]

    def test_preservation(self):
        self.assertEqual(len(self.raw), 1152)
        self.assertEqual(len(self.entries), 2304)
        self.assertEqual(
            [x["original_metadata"] for x in self.entries[:1152]], self.raw
        )
        lines = Path("data/raw/README.md").read_text("utf8").splitlines()
        offsets = Path("data/raw/datasets.json").read_text("utf8").splitlines()
        for x in self.entries:
            i = int(x["location"][2:]) - 1
            raw = x["original_metadata"]
            if isinstance(raw, str):
                self.assertEqual(lines[i], raw)
            else:
                self.assertEqual(
                    json.JSONDecoder().raw_decode(
                        "\n".join(offsets[i : i + 16]).lstrip()
                    )[0],
                    raw,
                )
                self.assertEqual(
                    x["release_id"], uid("r", {k: raw[k] for k in columns})
                )

    def test_pairs(self):
        entries = {x["upstream_record_id"]: x for x in self.entries}
        pairs = read("data/review/reconciliation.json")
        self.assertEqual(len(pairs), 1152)
        self.assertCountEqual(
            [x[k] for x in pairs for k in ("json", "readme")], entries.keys()
        )
        self.assertEqual(sum(p["invalid_label"] for p in pairs), 1)
        for x in pairs:
            self.assertEqual(
                entries[x["json"]]["release_id"], entries[x["readme"]]["release_id"]
            )
            self.assertFalse(x["differences"])

    def test_duplicates(self):
        counts = Counter(
            x["release_id"]
            for x in self.entries
            if isinstance(x["original_metadata"], dict)
        )
        self.assertEqual(len(counts), 1124)
        self.assertEqual(sum(n - 1 for n in counts.values()), 28)
        self.assertEqual(
            {k for k, v in counts.items() if v > 1},
            set(read("data/review/duplicates.json")["exact"]),
        )
