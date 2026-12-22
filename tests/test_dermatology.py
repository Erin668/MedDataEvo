import csv
import json
from pathlib import Path
import unittest


def load(name):
    return json.loads(Path(name).read_bytes())


class Dermatology(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {
            v["release_id"]: v
            for v in map(
                json.loads,
                Path("data/exports/dermatology_verified.jsonl")
                .read_text("utf8")
                .splitlines(),
            )
        }
        cls.audit = load("analysis/dermatology/statistics.json")
        cls.data = load("data/verified/dermatology.json")
        cls.refs = {x["evidence_id"]: x for x in load("data/verified/claims.json")}

    def test_complete_dermoscopy_coverage(self):
        original = load("data/processed/evidence.json")
        source = {x["upstream_record_id"]: x for x in original}
        for x in original:
            if (
                isinstance(x["original_metadata"], dict)
                and x["original_metadata"].get("section") == "Dermoscopy"
            ):
                self.assertIn(x["release_id"], self.rows)
        for rid, v in self.rows.items():
            self.assertEqual(
                v["original"],
                source[v["source_occurrences"][0]["id"]]["original_metadata"],
            )
            self.assertEqual(v["verified_fields"].keys(), v["field_evidence"].keys())
            self.assertTrue(
                all(
                    url.startswith("https://")
                    for urls in v["field_evidence"].values()
                    for url in urls
                )
            )
            for x in v["checks"]:
                if "claim_ref" in x:
                    self.assertEqual(self.refs[x["claim_ref"]]["target_id"], rid)

    def test_unmatched_candidates(self):
        unknown = [x for x in self.rows.values() if x["review_status"] == "unresolved"]
        self.assertEqual(len(unknown), self.audit["unresolved_identity"])
        for x in unknown:
            self.assertFalse(x["verified_fields"])

    def test_correction_trace(self):
        with open(
            "data/exports/dermatology_corrections.csv", encoding="utf8", newline=""
        ) as f:
            changes = list(csv.DictReader(f))
        self.assertEqual(
            len({r["release_id"] for r in changes}), self.audit["corrected"]
        )
        self.assertEqual(len(changes), self.audit["correction_rows"])
        for r in changes:
            v = self.rows[r["release_id"]]
            self.assertEqual(r["original_value"], str(v["original"][r["source_field"]]))
            self.assertTrue(r["evidence_urls"].startswith("https://"))

    def test_shared_task_denominators(self):
        tasks = self.data["tasks"]
        self.assertEqual(len({t["task_id"] for t in tasks}), 14)
        for x in self.rows.values():
            if x["group"] == "challenge":
                self.assertNotIn("number_of_images", x["verified_fields"])
                self.assertEqual(
                    set(x["verified_fields"]["original_tasks"]),
                    {t["objective"] for t in x["tasks"]},
                )
        pools = {}
        for t in tasks:
            split = tuple(
                t[k] for k in ["training_images", "validation_images", "test_images"]
            )
            self.assertEqual(pools.setdefault(t["image_pool"], split), split)
        self.assertEqual(pools["18-spatial"], (2594, 100, 1000))
        self.assertEqual(pools["19-main"], (25331, None, 8238))
        self.assertEqual(
            next(
                t["training_annotations"]
                for t in tasks
                if t["image_pool"] == "18-spatial" and t["code"] == "2"
            ),
            12970,
        )

    def test_no_species_or_scope_leakage(self):
        for row in self.rows.values():
            if row["group"] in [
                "comparative pathology",
                "preclinical melanoma",
                "mixed pathology",
                "mixed benchmark",
            ]:
                self.assertNotIn("number_of_patients", row["verified_fields"])
            if row["dataset_name"] in [
                "MED-NODE",
                "Fitzpatrick17k",
                "DFUC 2020",
                "PAD-UFES-20",
                "Dermofit Image Library",
            ]:
                self.assertNotIn(
                    "Dermoscopy", row["verified_fields"]["imaging_modality"]
                )

    def test_overlap_snapshot(self):
        d = load("data/verified/isic_overlap.json")
        p = {(v["left"], v["right"]): v for v in d["intersections"]}
        self.assertEqual(len(p), 55)
        self.assertEqual(p["2018-train", "2019-train"]["common"], 10015)
        self.assertEqual(p["2018-test", "2019-test"]["common"], 1512)
        self.assertEqual(p["2016-test", "2017-train"]["common"], 305)
        self.assertEqual(d["manifests"]["2018-train"]["distinct_lesion_ids"], 7470)
        for (a, b), v in p.items():
            self.assertLessEqual(v["common"], v["normalized"])
            self.assertLessEqual(
                v["normalized"], min(d["manifests"][i]["distinct"] for i in [a, b])
            )
        for edge in map(
            json.loads,
            Path("data/exports/dermatology_lineage.jsonl")
            .read_text("utf8")
            .splitlines(),
        ):
            self.assertIn(edge["source_release_id"], self.rows)
            self.assertIn(edge["target_release_id"], self.rows)
            self.assertTrue(edge.get("evidence_url") or edge.get("evidence_urls"))
