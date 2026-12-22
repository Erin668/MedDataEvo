"""Offline migration and evidence integration. Run from the repository root."""

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from functools import lru_cache

from jsonschema import Draft202012Validator


def read(path):
    return json.loads(Path(path).read_bytes())


def write(path, value):
    p = Path(path)
    p.parent.mkdir(exist_ok=True, parents=True)
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    p.write_bytes(value.encode())


def uid(kind, *key):
    return (
        kind
        + "-"
        + hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:16]
    )


def schema(kind):
    return read(f"schemas/{kind}.schema.json")


@lru_cache(None)
def vocab(key):
    return read(f"taxonomy/{key}.yaml")


def snapshot():
    m = read("data/raw/manifest.json")
    for name, spec in m["files"].items():
        if (
            hashlib.sha256(Path("data/raw", name).read_bytes()).hexdigest()
            != spec["sha256"]
        ):
            raise ValueError(name)
    return m["repository"] + "/blob/" + m["commit"] + "/"


columns = "name url year dim modality structure samples label task diseases".split()


def parse_row(line):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    link = re.fullmatch(r"\[(.*?)\]\((.*)\)", cells[1])
    name, url = (s.strip() for s in link.groups()) if link else (cells[1], "")
    return (
        dict(
            zip(
                columns,
                [name, url] + cells[2:6] + [cells[6], cells[7] == "Yes"] + cells[8:],
            )
        ),
        cells[7],
    )


def migrate():
    base = snapshot()
    records = read("data/raw/datasets.json")
    sources, audit, grouped = [], [], defaultdict(list)
    unmatched = set(range(len(records)))
    lines = Path("data/raw/README.md").read_text("utf8").splitlines()
    json_path = read("data/raw/manifest.json")["files"]["datasets.json"]["path"]

    def attach(row, raw, path, location):
        key = {k: row[k] for k in columns}
        rid = uid("r", key)
        sid = uid("src", base, path, location)
        sources.append(
            dict(
                upstream_record_id=sid,
                upstream_url=base + path + location,
                original_metadata=raw,
                location=location,
                release_id=rid,
            )
        )
        grouped[rid].append(sid)
        return sid

    offsets = [
        i
        for i, line in enumerate(
            Path("data/raw/datasets.json").read_text("utf8").splitlines(), 1
        )
        if line.strip() == "{"
    ]
    if len(offsets) != len(records):
        raise ValueError("Re-audit the JSON layout before assigning source lines")
    ids = [
        attach(x, x, json_path, "#L" + str(offsets[i])) for i, x in enumerate(records)
    ]
    for i, line in enumerate(lines, 1):
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        row, label = parse_row(line)
        sid = attach(row, line, "README.md", "#L" + str(i))
        candidates = [j for j in sorted(unmatched) if records[j]["name"] == row["name"]]
        best = min(
            candidates,
            key=lambda j: sum(records[j][k] != row[k] for k in columns),
            default=None,
        )
        if best is not None:
            unmatched.remove(best)
        diff = [k for k in columns if best is None or records[best][k] != row[k]]
        audit.append(
            dict(
                readme=sid,
                json=ids[best] if best is not None else None,
                differences=diff,
                invalid_label=label not in ["Yes", "No"],
            )
        )
    for j in sorted(unmatched):
        audit.append(
            dict(readme=None, json=ids[j], differences=columns, invalid_label=False)
        )
    write("data/processed/evidence.json", sources)
    write("data/review/reconciliation.json", audit)
    return sources, audit, grouped


def build():
    sources, audit, groups = migrate()
    lookup = {s["upstream_record_id"]: s for s in sources}
    bad = {x["readme"] for x in audit if x["invalid_label"]}
    diff = {x[k] for x in audit if x["differences"] for k in ["json", "readme"]}
    claims = read("data/verified/claims.json")
    fields = schema("release")["properties"]
    datasets, releases, tasks, edges, subsets = {}, {}, [], [], []
    names, urls = defaultdict(list), defaultdict(list)
    queue = {}
    for rid, ids in groups.items():
        source = lookup[ids[0]]
        x = source["original_metadata"]
        if isinstance(x, str):
            x = parse_row(x)[0]
        name, url = x["name"], x["url"]
        norm = re.sub(r"\s+", " ", name.casefold()).strip()
        did = uid("d", norm, url)
        fid = uid("f", norm, url)
        datasets.setdefault(
            did,
            dict(dataset_id=did, dataset_name=name, dataset_family_id=fid, releases=[]),
        )["releases"].append(rid)
        names[norm].append(rid)
        if url:
            urls[url.rstrip("/")].append(rid)
        issues = queue[rid] = []
        malformed = bool(bad.intersection(ids))
        if malformed:
            issues.append("Possible column shift")
        if diff.intersection(ids):
            issues.append("Source disagreement")
        if not url or " " in url:
            issues.append("Missing or unescaped link")
        r = releases[rid] = dict.fromkeys(fields)
        prov = {}
        r.update(
            dataset_id=did,
            dataset_family_id=fid,
            release_id=rid,
            dataset_name=name,
            upstream_record_id=ids,
            upstream_url=source["upstream_url"],
            original_metadata="evidence.json#" + ids[0],
            field_level_provenance=prov,
            extraction_method="Paired inventory transcription and explicit rules",
            confidence="Field-specific",
            verification_status="unverified",
            evidence_sources=[lookup[i]["upstream_url"] for i in ids],
            reported_anatomy=x["structure"],
            reported_condition=x["diseases"],
            reported_scale=x["samples"],
            reported_task=x["task"],
            reported_label=None if malformed else x["label"],
            reported_modality=x["modality"],
            dimensionality=x["dim"],
        )

        def setfield(key, value, why, status="inferred"):
            r[key] = value
            prov[key] = dict(
                status=status,
                source=why,
                confidence="high" if status == "verified_present" else "low",
            )

        for k in ["dataset_family_id", "dataset_id"]:
            setfield(k, r[k], "Exact normalized name and URL; provisional identity")
        if re.fullmatch(r"(19|20)\d\d", x["year"]):
            setfield(
                "release_year",
                int(x["year"]),
                "Inventory year proxy; date semantics unverified",
            )
        else:
            issues.append("Unknown year")
        if x.get("access", "unknown") != "unknown":
            setfield("access_type", x["access"], "Upstream URL rule")
        if not malformed and x["structure"] in vocab("anatomies"):
            setfield("organ", [x["structure"]], "Exact anatomy lexicon")
        if len(ids) == 2 and x.get("section") in vocab("specialties"):
            setfield(
                "medical_specialty",
                [vocab("specialties")[x["section"]]],
                "Section proxy",
            )
        mods = [
            vocab("modalities").get(s.strip()) for s in re.split("[,/+]", x["modality"])
        ]
        if all(mods):
            setfield("imaging_modality", sorted(set(mods)), "Exact modality lexicon")
        a = [
            code
            for token, code in [
                ("2d", "A2"),
                ("3d", "A3"),
                ("video", "A4"),
                ("2d+text", "A8"),
            ]
            if token in x["dim"].lower()
        ]
        tokens = (
            []
            if malformed or x["task"] == "NA"
            else [t.strip() for t in re.split("[,/+]", x["task"]) if t.strip()]
        )
        caps = sorted(
            {vocab("tasks")[t.lower()] for t in tokens if t.lower() in vocab("tasks")}
        )
        b = (["B2"] if "C1" in caps and x["label"] else []) + (
            ["B10"] if "C10" in caps else []
        )
        setfield("representation", a or ["A13"], "dim tokens")
        setfield("supervision", b or ["B18"], "Cls with Yes or explicit VQA")
        setfield("target_capabilities", caps or ["C21"], "Exact task lexicon")
        claim = claims.get(name, {})
        sub = None
        if claim:
            evidence = claim["url"]
            r.update(last_verified="2026-12-22", verification_status="partial")
            r["evidence_sources"].append(evidence)
            state = "inferred" if claim.get("provisional") else "verified_present"
            if claim.get("provisional"):
                issues.append("Verify inventory-to-paper match")
                r.update(verification_status="provisional", last_verified=None)
            for k, v in claim["fields"].items():
                setfield(k, v, evidence, state)
            if r["output_structure"]:
                setfield(
                    "sample_representation",
                    r["input_structure"] + " + " + r["output_structure"],
                    evidence,
                    state,
                )
            if r["dimensionality"] != x["dim"]:
                issues.append("Documented dimensionality correction")
            if "subset" in claim:
                sub = uid("sub", rid, claim["subset"])
                subsets.append(
                    dict(
                        subset_id=sub,
                        release_id=rid,
                        name=claim["subset"],
                        evidence_url=evidence,
                    )
                )
        for status, labels in [
            ("reported", tokens),
            ("original", r["original_tasks"] or []),
            ("subsequent", r["subsequent_tasks"] or []),
            ("potential", r["potential_applications"] or []),
        ]:
            for t in sorted(set(labels)):
                tasks.append(
                    dict(
                        task_id=uid("t", rid, status, t),
                        release_id=rid,
                        subset_id=sub,
                        objective=t,
                        status=status,
                        source=claim["url"] if status != "reported" else ids[0],
                    )
                )
        for k, v in r.items():
            if k != "field_level_provenance" and v is not None and k not in prov:
                setfield(
                    k,
                    v,
                    ids[0],
                    (
                        "reported"
                        if k.startswith("reported")
                        or k in ["dataset_name", "dimensionality"]
                        else "inferred"
                    ),
                )
        if malformed:
            for k in [
                "reported_task",
                "reported_scale",
                "reported_condition",
                "reported_anatomy",
            ]:
                setfield(k, r[k], ids[0], "conflicting")
        if (
            "B18" in r["supervision"]
            or "C21" in r["target_capabilities"]
            or "A13" in r["representation"]
        ):
            issues.append("Incomplete axis coverage")

    for name, claim in claims.items():
        (child,) = names[name.casefold()]
        if "edge" not in claim or claim.get("provisional"):
            continue
        kind, parent, addition = claim["edge"]
        (parent_id,) = names[parent.casefold()]
        c, p = releases[child], releases[parent_id]
        edges.append(
            dict(
                relationship_id=uid("edge", child, parent_id, kind),
                source_dataset_id=c["dataset_id"],
                target_dataset_id=p["dataset_id"],
                relationship_type=kind,
                evidence_url=claim["url"],
                evidence_description=claim["note"],
                verification_status="verified",
                newly_added_information=addition,
            )
        )
        for obj, key, value in [
            (c, "newly_added_information", addition),
            (c, "dataset_evolution_type", kind),
        ] + (
            [
                (c, "parent_datasets", [p["dataset_id"]]),
                (p, "derived_datasets", [c["dataset_id"]]),
            ]
            if kind != "overlaps_with"
            else []
        ):
            obj[key] = value
            obj["field_level_provenance"][key] = dict(
                source=claim["url"], confidence="high", status="verified_present"
            )
    duplicates = []
    for label, index in [("name", names), ("url", urls)]:
        for key, members in index.items():
            if len(members) < 2:
                continue
            changes = [
                k
                for k in columns
                if len({lookup[groups[m][0]]["original_metadata"][k] for m in members})
                > 1
            ]
            duplicates.append(
                dict(match=label, key=key, members=members, variation=changes)
            )
            for m in members:
                queue[m].append("Shared " + label)
    exact = {k: v for k, v in groups.items() if len(v) > 2}
    write("data/review/duplicates.json", dict(exact=exact, candidates=duplicates))
    for rid, r in releases.items():
        r["review_notes"] = "; ".join(
            queue[rid] + ["Check identity, dates, units, task scope and rights"]
        )
        r["field_level_provenance"]["review_notes"] = dict(
            source="Review rules", confidence="low", status="inferred"
        )
    write("data/review/queue.json", {k: v["review_notes"] for k, v in releases.items()})
    tables = dict(
        dataset=list(datasets.values()),
        release=list(releases.values()),
        task=tasks,
        relationship=edges,
        evidence=sources,
    )
    write("data/processed/subsets.json", subsets)
    for key, rows in tables.items():
        write("data/processed/" + key + ".json", rows)
    diff_count = sum(bool(x["differences"]) for x in audit)
    stats = dict(
        readme_rows=sum(bool(x["readme"]) for x in audit),
        json_rows=sum(bool(x["json"]) for x in audit),
        imported_source_occurrences=len(sources),
        paired=sum(bool(x["readme"] and x["json"]) for x in audit),
        malformed_rows=len(bad),
        missing_links=sum(not x["url"] for x in read("data/raw/datasets.json")),
        reconciliation_disagreements=diff_count,
        exact_duplicate_groups=len(exact),
        confirmed_redundant_rows=sum(len(v) // 2 - 1 for v in exact.values()),
        candidate_groups=len(duplicates),
        candidate_releases=len({m for d in duplicates for m in d["members"]}),
        conflicting_identity_groups=sum(
            len(d["releases"]) > 1 for d in datasets.values()
        ),
        documented_corrections=sum(
            "Documented dimensionality correction" in q for q in queue.values()
        ),
        families=len(datasets),
        releases=len(releases),
        task_assertions=len(tasks),
        subsets=len(subsets),
        verified_edges=len(edges),
        fully_verified=sum(
            r["verification_status"] == "verified" for r in releases.values()
        ),
        partially_verified=sum(
            r["verification_status"] == "partial" for r in releases.values()
        ),
        provisional_matches=sum(
            r["verification_status"] == "provisional" for r in releases.values()
        ),
        unresolved=sum(bool(q) for q in queue.values()),
        manual_review=len(queue),
        inferred_labels=sum(
            len(r[k])
            for r in releases.values()
            for k in axes
            if r["field_level_provenance"][k]["status"] == "inferred"
            and unknown[k] not in r[k]
        ),
        releases_with_inference=sum(
            any(
                r["field_level_provenance"][k]["status"] == "inferred"
                and unknown[k] not in r[k]
                for k in axes
            )
            for r in releases.values()
        ),
    )
    write("data/processed/statistics.json", stats)
    print(stats)
    return tables, stats


axes = dict(
    representation="representations",
    supervision="supervision",
    target_capabilities="capabilities",
)
unknown = dict(zip(axes, ["A13", "B18", "C21"]))


def validate(tables):
    for key, rows in tables.items():
        validator = Draft202012Validator(schema(key))
        for row in rows:
            validator.validate(row)
        field = "upstream_record_id" if key == "evidence" else key + "_id"
        assert len({row[field] for row in rows}) == len(rows)
    for r in tables["release"]:
        for k, v in axes.items():
            assert set(r[k]) <= vocab(v).keys()
    nodes = {d["dataset_id"] for d in tables["dataset"]}
    for e in tables["relationship"] + read("data/review/suspected.json"):
        Draft202012Validator(schema("relationship")).validate(e)
        assert {e["source_dataset_id"], e["target_dataset_id"]} <= nodes
        assert e["source_dataset_id"] != e["target_dataset_id"]


if __name__ == "__main__":
    import sys
    from publish import publish

    tables, stats = build()
    validate(tables)
    if "validate" not in sys.argv:
        publish(tables, stats)
