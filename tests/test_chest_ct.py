import json
import unittest
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_bytes())


class ChestCT(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [
            json.loads(line)
            for line in Path("data/exports/chest_ct_verified.jsonl")
            .read_bytes()
            .splitlines()
        ]
        cls.sources = {
            e["upstream_record_id"]: r for r in cls.rows for e in r["original_records"]
        }
        cls.stats = read("analysis/chest_ct/statistics.json")
        cls.graph = read("data/exports/evolution/ct.json")
        cls.nodes = {n["id"]: n for n in cls.graph["nodes"]}
        cls.by_release = {r["release_id"]: r for r in cls.rows}

    def record(self, key):
        return self.by_release[self.nodes[key]["inventory_release"]]

    def test_inventory(self):
        self.assertEqual(len(self.sources), self.stats["source_rows"])
        self.assertEqual(len(self.rows), len(self.by_release))
        for e in read("data/processed/evidence.json"):
            a = e["original_metadata"]
            if isinstance(a, dict) and a["section"].strip() in (
                "3D CT Datasets",
                "CT Datasets",
            ):
                self.assertIn(e["upstream_record_id"], self.sources)
        self.assertEqual(
            sum(
                self.stats[k]
                for k in ("partial", "component_only", "unresolved", "excluded")
            ),
            len(self.rows),
        )

    def test_field_provenance(self):
        for r in self.rows:
            self.assertEqual(set(r["verified_fields"]), set(r["field_evidence"]))
            for links in r["field_evidence"].values():
                self.assertTrue(links and set(links) <= set(r["source_urls"]))
            for v in r.get("observations", []):
                self.assertIn(v["url"], r["source_urls"])
            if r["status"] != "partial":
                self.assertFalse(r["verified_fields"])

    def test_units(self):
        self.assertEqual(
            self.record("ct635")["verified_fields"]["number_of_patients"], 1010
        )
        lu = self.record("ct504")
        self.assertEqual(lu["verified_fields"]["number_of_volumes"], 888)
        self.assertNotIn("number_of_patients", lu["verified_fields"])
        self.assertEqual(len(lu["task_records"]), 2)
        self.assertIn(1186, [v["count"] for v in lu["observations"]])
        self.assertEqual(
            self.record("ct638")["verified_fields"]["number_of_patients"], 26254
        )
        self.assertEqual(
            {v["count"] for v in self.record("ct708")["observations"]}, {78, 172, 402}
        )
        self.assertEqual(
            self.record("ct598")["verified_fields"]["number_of_patients"], 422
        )
        self.assertEqual(
            self.record("ct696")["verified_fields"]["number_of_patients"], 37 + 3
        )

    def test_relationships(self):
        edges = {(e["source"], e["target"]): e for e in self.graph["edges"]}
        self.assertFalse(edges["ct530", "ct531"]["directional"])
        self.assertEqual(edges["ct504", "ct0"]["status"], "suspected")
        for a, b in [
            (635, 504),
            (598, 708),
            (638, 533),
            (533, 1),
            (635, 41),
            (614, 707),
        ]:
            self.assertTrue(edges["ct" + str(a), "ct" + str(b)]["directional"])
        self.assertEqual(
            len({tuple(n["position"]) for n in self.nodes.values()}), len(self.nodes)
        )
