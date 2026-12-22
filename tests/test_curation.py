"""Synthetic evidence is confined to disposable fixtures."""

import sys, unittest, shutil, subprocess, tempfile, os, hashlib
from pathlib import Path
from copy import deepcopy


sys.path.insert(0, "scripts")
from pipeline import read, write, uid, validate
from curation import assertions, resolve, enrich, register, families, reconcile_pages
from jsonschema import ValidationError


def claim(i, target, fields, scope="release", date="2024-02-29", **extra):
    return dict(
        evidence_id=i,
        target_id=target,
        verification_scope=scope,
        verified_fields=fields,
        verified_at=date,
        source_url="https://example.invalid/" + i,
        source_type="fixture",
        source_title="Synthetic test",
        verification_method="Fixture",
        evidence_description="Test only",
        **extra,
    )


class Curation(unittest.TestCase):
    def test_conflict_and_correction(self):
        a = claim("a", "r", {"number_of_patients": 2, "release_year": 2001})
        b = claim("b", "r", {"number_of_patients": 3})
        c = claim(
            "c",
            "r",
            {"number_of_patients": 4},
            supersedes=["a", "b"],
            date="2025-01-01",
        )
        r = dict(
            number_of_patients=None,
            release_year=None,
            field_level_provenance={},
            evidence_sources=[],
            representation=["A2"],
            supervision=["B2"],
            target_capabilities=["C1"],
        )
        before = deepcopy(r)
        enrich(r, [a, b], [])
        self.assertEqual(r["verification_status"], "conflicting")
        self.assertIsNone(r["number_of_patients"])
        enrich(before, assertions([a, b, c])["release", "r"], [])
        self.assertEqual(before["release_year"], 2001)
        self.assertEqual(before["number_of_patients"], 4)
        self.assertEqual(before["last_verified"], "2025-01-01")
        self.assertEqual(before["verification_status"], "partial")
        self.assertEqual(
            [
                x["status"]
                for x in before["field_level_provenance"]["number_of_patients"][
                    "history"
                ]
            ],
            ["superseded", "superseded", "verified_present"],
        )

    def test_agreement(self):
        x = resolve([claim(i, "r", {"country": "Fixture"}) for i in ["a", "b"]])[
            "country"
        ]
        self.assertEqual(x["status"], "verified_present")
        self.assertEqual(len(x["history"]), 2)

    def test_invalid_references(self):
        with self.assertRaises(ValueError):
            assertions([claim("a", "id", {"year": 1}, supersedes=["missing"])])
        with self.assertRaises(ValidationError):
            assertions([claim("a", "id", {"year": 1}, date="2025-02-29")])
        with self.assertRaises(ValueError):
            families(
                {"d": {"dataset_name": "Test"}},
                [dict(family_id="f", members=["d"], evidence_id="missing")],
                {},
                {},
            )

    def test_membership_and_crosswalk(self):
        d = {i: dict(dataset_name="Duplicate") for i in ["d1", "d2"]}
        legacy = {"d1": "f1", "d2": "f2"}
        f, x = families(d, [], {}, legacy)
        self.assertEqual(set(f), {"f1", "f2"})
        ev = claim("ev", "series", {"members": list(d)}, "family")
        f, x = families(
            d,
            [
                dict(
                    family_id="series",
                    members=list(d),
                    name="Fixture",
                    evidence_id="ev",
                )
            ],
            assertions([ev]),
            legacy,
        )
        self.assertEqual(x, {"f1": "series", "f2": "series"})
        self.assertEqual(f["series"]["verification_status"], "verified")

    def test_page_ownership(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path.cwd()
            try:
                os.chdir(folder)
                name = "dataset-cards/a.md"
                reconcile_pages(
                    {name: "body", "dataset-cards/z.md": "old"}, "index.json", {}
                )
                write("dataset-cards/manual.md", "notes")
                reconcile_pages({"dataset-cards/b.md": "new"}, "index.json", {"a": "b"})
                self.assertFalse(Path("dataset-cards/z.md").exists())
                self.assertIn("b.md", Path(name).read_text())
                write(name, "manual edit")
                with self.assertRaises(ValueError):
                    reconcile_pages({name: "replacement"}, "index.json", {})
                self.assertEqual(Path("dataset-cards/manual.md").read_text(), "notes")
            finally:
                os.chdir(root)

    def test_pinned_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path.cwd()
            try:
                os.chdir(tmp)
                p = Path("data/sources/test.json")
                write(p, [dict(key="item", name="Fixture")])
                src = dict(
                    source_id="test",
                    source_url="https://example.invalid",
                    path="test.json",
                    sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                )
                self.assertEqual(len(register([src], [], {})), 1)
                write(p, [])
                with self.assertRaises(ValueError):
                    register([src], [], {})
            finally:
                os.chdir(root)

    def test_incremental_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            for folder in ["scripts", "schemas", "taxonomy", "data/raw"]:
                shutil.copytree(folder, p / folder)
            write(p / "data/review/suspected.json", [])
            for key, default in [
                ("families", []),
                ("legacy_families", {}),
                ("redirects", {}),
            ]:
                write(p / f"data/verified/{key}.json", default)
            candidates = [
                x
                for x in read("data/processed/evidence.json")
                if isinstance(x["original_metadata"], dict)
                and x["original_metadata"].get("name") == "ImageCLEF 2016"
                and x["location"].startswith("#L")
            ]
            ids = {x["release_id"] for x in candidates}
            self.assertEqual(len(ids), 7)
            target = sorted(ids)[0]
            additions = [
                dict(key=k, name="ImageCLEF 2016", dataset_id="fixture", release_id=k)
                for k in ["v1", "v2"]
            ]
            write(
                p / "data/sources/registry.json",
                [
                    dict(
                        source_id="manual",
                        source_url="https://example.invalid",
                        records=additions,
                    )
                ],
            )
            tasks = [
                dict(
                    task_id=k,
                    release_id="v1",
                    objective=k,
                    status="original",
                    source="https://example.invalid",
                )
                for k in ["t1", "t2"]
            ]
            write(p / "data/verified/tasks.json", tasks)
            write(
                p / "data/verified/subsets.json",
                [
                    dict(
                        subset_id=k,
                        task_id="t1",
                        release_id="v1",
                        name=k,
                        evidence_url="https://example.invalid",
                    )
                    for k in ["s1", "s2"]
                ],
            )
            cs = [
                claim("count", target, {"number_of_patients": 17}),
                claim(
                    "year",
                    "v1",
                    {"release_year": 2021, "institution": "Test only"},
                    relationship=dict(
                        relationship_type="derived_from",
                        target_release_id=target,
                        newly_added_information="Fixture",
                    ),
                ),
            ]
            for scope, key in [
                ("task", "t1"),
                ("subset", "s1"),
                ("dataset", "fixture"),
            ]:
                cs.append(claim(scope, key, {"note": "Scoped"}, scope))
            write(p / "data/verified/claims.json", cs)
            subprocess.run([sys.executable, "scripts/pipeline.py"], cwd=p, check=True)
            rows = {r["release_id"]: r for r in read(p / "data/processed/release.json")}
            self.assertEqual(
                [i for i in ids if rows[i]["number_of_patients"] == 17], [target]
            )
            self.assertEqual(rows["v1"]["release_year"], 2021)
            self.assertEqual(rows["v1"]["institution"], "Test only")
            self.assertIsNone(rows["v2"]["release_year"])
            self.assertEqual(
                rows["v1"]["parent_datasets"], [rows[target]["dataset_id"]]
            )
            ts = {t["task_id"]: t for t in read(p / "data/processed/task.json")}
            self.assertEqual(ts["t1"]["subset_ids"], ["s1", "s2"])
            self.assertEqual(ts["t2"]["subset_ids"], [])
            self.assertEqual(
                read(p / "data/processed/statistics.json")["independent_releases"], 2
            )
            self.assertEqual(
                read(p / "data/processed/evidence.json")[-1]["original_metadata"],
                additions[-1],
            )
            self.assertTrue((p / "dataset-cards/v1.md").exists())

    def test_no_implicit_match(self):
        c = claim("bad", "r", {"release_year": 2020})
        c["name"] = "ImageCLEF 2016"
        del c["target_id"]
        with self.assertRaises(ValidationError):
            assertions([c])

    def test_verified_threshold(self):
        from curation import core

        r = dict.fromkeys(core)
        r.update(field_level_provenance={}, evidence_sources=[])
        fields = dict(
            dataset_name="Fixture",
            release_year=2020,
            homepage_url="https://example.invalid",
            licence="Fixture",
            access_type="Fixture",
            sample_representation="Fixture",
            representation=["A2"],
            supervision=["B2"],
            target_capabilities=["C1"],
            original_tasks=["Fixture"],
        )
        enrich(r, [claim("fixture", "r", fields)], [])
        self.assertEqual(r["verification_status"], "verified")
        self.assertEqual(r["last_verified"], "2024-02-29")

    def test_scope_separation(self):
        claims = assertions(
            [
                claim(x, "id", {"note": x}, x)
                for x in ["family", "dataset", "task", "subset"]
            ]
        )
        self.assertNotIn(("release", "id"), claims)
        for (scope, key), items in claims.items():
            self.assertEqual(resolve(items)["note"]["value"], scope)
