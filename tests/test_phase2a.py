import csv, json, sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))
import phase2a as ph


def rows(name):
    with open("data/exports/" + name + ".csv", encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


class ResearchViews(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = json.loads(Path("data/processed/release.json").read_bytes())
        cls.byid = {r["release_id"]: r for r in cls.raw}
        cls.audit = rows("sample_representation_audit")

    def test_provenance(self):
        expect = {
            i
            for i, r in self.byid.items()
            if ph.IO <= ph.verified(r) and "sample_representation" not in ph.verified(r)
        }
        expect.update(
            json.loads(Path("data/verified/phase2a_bindings.json").read_bytes())
        )
        self.assertEqual(expect, {x["release_id"] for x in self.audit})
        for x in self.audit:
            if x["verification_status"] == ph.DERIVED:
                self.assertTrue(x["task_id"] and json.loads(x["evidence_ids"]))
                self.assertNotIn(
                    "sample_representation", ph.verified(self.byid[x["release_id"]])
                )
            elif x["verification_status"] == ph.DIRECT:
                self.assertIn(
                    x["human_readable_representation"],
                    self.byid[x["release_id"]]["sample_representation"],
                )
            else:
                self.assertTrue(x["reason"] and not x["human_readable_representation"])

    def test_tasks(self):
        a = [
            x
            for x in self.audit
            if self.byid[x["release_id"]]["dataset_name"] == "Cholec80"
        ]
        self.assertEqual(len({x["task_id"] for x in a}), 2)
        self.assertEqual({x["scope"] for x in a}, {"25 fps", "1 fps"})
        self.assertEqual(
            {x["human_readable_representation"] for x in a},
            {"Videos + Phase labels", "Videos + Tool labels"},
        )
        self.assertFalse(
            any(
                x["human_readable_representation"]
                for x in self.audit
                if self.byid[x["release_id"]]["dataset_name"] == "HyperKvasir"
            )
        )

    def test_identity(self):
        for (
            name
        ) in "ISIC16 ISIC17 ISIC18 ISIC19 ISIC20 Derm7pt PAD-UFES-20 CATCH HAM10000".split():
            r = next(r for r in self.raw if r["dataset_name"] == name)
            self.assertIn("dataset_name", ph.verified(r))
            self.assertTrue(
                r["field_level_provenance"]["dataset_name"]["source"].startswith(
                    "https://"
                )
            )
        self.assertTrue(any("dataset_name" not in ph.verified(r) for r in self.raw))

    def test_eligibility(self):
        r = dict(
            verification_status="partial",
            field_level_provenance={
                k: dict(status=ph.DIRECT)
                for k in ["dataset_name", "release_year", "supervision"]
            },
        )
        v = ph.indicators(r, False, False)
        self.assertTrue(v["supervision_ready"])
        self.assertFalse(v["access_verified"] or v["representation_ready"])
        r["verification_status"] = "conflicting"
        self.assertFalse(ph.indicators(r, True, True)["evolution_analysis_ready"])

    def test_screening(self):
        ledger = rows("global_screening_ledger")
        self.assertEqual(len(ledger), len(self.raw))
        self.assertEqual(set(self.byid), {x["release_id"] for x in ledger})
        self.assertTrue(
            any("excluded" in x.values() and "partial" in x.values() for x in ledger)
        )

    def test_unresolved(self):
        gaps = rows("unresolved_core_fields")
        self.assertEqual(
            len(gaps), sum(len(ph.core - ph.verified(r)) for r in self.raw)
        )
        r = next(r for r in self.raw if r["dataset_name"] == "Cholec80")
        p = dict(
            r["field_level_provenance"], sample_representation={"status": "conflicting"}
        )
        checks = ph.samples(dict(r, field_level_provenance=p), [], {})
        self.assertEqual(checks[0]["reason"], "Conflicting sample evidence")
        self.assertEqual(p["sample_representation"]["status"], "conflicting")

    def test_prior_task_ledger(self):
        data = [
            json.loads(l)
            for l in Path("data/exports/research_axes.jsonl").read_bytes().splitlines()
        ]
        samples = next(r["task_samples"] for r in data if r["dataset_name"] == "ISIC18")
        self.assertEqual(len(samples), 3)
        self.assertEqual({s["scope"] for s in samples}, {"18-spatial", "18-diagnosis"})
        self.assertTrue(all(s["verification_status"] == ph.DIRECT for s in samples))
