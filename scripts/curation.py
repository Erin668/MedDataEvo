"""Scoped assertions. No name lookup or clock access is allowed here."""

from collections import defaultdict, Counter
from hashlib import sha256
from pathlib import Path
from datetime import date
import json, re
from jsonschema import Draft202012Validator, FormatChecker
from pipeline import read, write, uid, schema, columns, unknown


def require(ok, message):
    if not ok:
        raise ValueError(message)


def index(rows, key):
    out = {}
    for row in rows:
        i = row[key]
        require(
            re.fullmatch("[A-Za-z0-9_-]+", i) and i not in out,
            "Invalid or duplicate ID: " + i,
        )
        out[i] = row
    return out


def register(registry, sources, groups):
    mapping = {}
    used = {x["upstream_record_id"] for x in sources}
    for sid, src in index(registry, "source_id").items():
        require(re.match(r"https?://\S+$", src["source_url"]), sid)
        if "path" in src:
            path = Path("data/sources", src["path"]).resolve()
            require(
                Path("data/sources").resolve() in path.parents
                and sha256(path.read_bytes()).hexdigest() == src["sha256"],
                sid,
            )
            records = read(path)
        else:
            records = src["records"]
        for key, item in index(records, "key").items():
            rid = item.get("release_id", uid("r", sid, key))
            did = item.get("dataset_id", uid("d", sid, key))
            ref = uid("src", sid, key)
            require(rid not in groups and ref not in used and item["name"].strip(), rid)
            require(all(re.fullmatch("[A-Za-z0-9_-]+", x) for x in [rid, did]), rid)
            used.add(ref)
            sources.append(
                dict(
                    upstream_record_id=ref,
                    upstream_url=src["source_url"],
                    location=sid + "/" + key,
                    original_metadata=item,
                    release_id=rid,
                )
            )
            groups[rid] = [ref]
            mapping[rid] = did
    return mapping


def normalize(x):
    return {
        **dict.fromkeys(columns, ""),
        "task": "NA",
        "label": None,
        **x,
        "year": str(x.get("year", "")),
    }


def assertions(rows):
    validator = Draft202012Validator(schema("claim"), format_checker=FormatChecker())
    for c in rows:
        validator.validate(c)
        if c["verified_at"]:
            date.fromisoformat(c["verified_at"])
        require(c["verified_at"] or c.get("provisional"), "Missing verification date")
        require(c["verified_fields"] or c.get("relationship"), "Empty claim")
        if "relationship" in c:
            require(
                c["verification_scope"] == "release" and not c.get("provisional"),
                "Invalid edge scope",
            )
    ids = index(rows, "evidence_id")
    scoped = defaultdict(list)
    for c in rows:
        scoped[c["verification_scope"], c["target_id"]].append(c)
        for old in c.get("supersedes", []):
            p = ids.get(old)
            require(
                p
                and p["target_id"] == c["target_id"]
                and p["verification_scope"] == c["verification_scope"]
                and p["verified_fields"].keys() & c["verified_fields"].keys()
                and not c.get("provisional")
                and (p["verified_at"] or "") <= c["verified_at"],
                "Invalid supersession: " + old,
            )

    def visit(i, stack):
        require(i not in stack, "Circular supersession")
        for j in ids[i].get("supersedes", []):
            visit(j, stack | {i})

    for i in ids:
        visit(i, set())
    return scoped


def resolve(claims):
    fields = defaultdict(list)
    for c in claims:
        for k, v in c["verified_fields"].items():
            fields[k].append(
                dict(
                    evidence_id=c["evidence_id"],
                    value=v,
                    verified_at=c["verified_at"],
                    source=c["source_url"],
                    status="inferred" if c.get("provisional") else "verified_present",
                )
            )
    out = {}
    for k, items in fields.items():
        retired = {
            i
            for c in claims
            if k in c["verified_fields"]
            for i in c.get("supersedes", [])
        }
        for x in items:
            if x["evidence_id"] in retired:
                x["status"] = "superseded"
        active = [x for x in items if x["status"] == "verified_present"] or [
            x for x in items if x["status"] == "inferred"
        ]
        best = max(active, key=lambda x: (x["verified_at"] or "", x["evidence_id"]))
        out[k] = dict(best, history=items)
        if len({json.dumps(x["value"], sort_keys=True) for x in active}) > 1:
            out[k].update(status="conflicting", value=None)
    return out


core = set(
    "dataset_name release_year homepage_url licence access_type sample_representation representation supervision target_capabilities original_tasks".split()
)
protected = set(
    "release_id dataset_id dataset_family_id upstream_record_id upstream_url original_metadata evidence_sources field_level_provenance verification_status last_verified review_notes extraction_method confidence".split()
)


def enrich(r, claims, issues):
    prov = r["field_level_provenance"]
    vals = resolve(claims)
    for k, x in vals.items():
        require(
            k in r and k not in protected and not k.startswith("reported_"),
            "Invalid release field: " + k,
        )
        for assertion in x["history"]:
            value = assertion["value"]
            require(value is not None and value != "" and value != [], k)
            Draft202012Validator(schema("release")["properties"][k]).validate(value)
        x["baseline"] = dict(value=r[k], provenance=prov.get(k))
        if x["status"] == "conflicting":
            issues.append("Conflicting evidence: " + k)
            r[k] = (
                [unknown[k]] if k in unknown else None if k != "dataset_name" else r[k]
            )
        else:
            r[k] = x["value"]
        prov[k] = dict(
            x, confidence="high" if x["status"] == "verified_present" else "low"
        )
    for c in claims:
        if c["source_url"] not in r["evidence_sources"]:
            r["evidence_sources"].append(c["source_url"])
    good = {k for k, x in vals.items() if x["status"] == "verified_present"}
    conflict = any(x["status"] == "conflicting" for x in vals.values())
    if r["release_year"] and "Unknown year" in issues:
        issues.remove("Unknown year")
    if (
        all(code not in r[k] for k, code in unknown.items())
        and "Incomplete axis coverage" in issues
    ):
        issues.remove("Incomplete axis coverage")
    if "dimensionality" in vals and prov["dimensionality"]["baseline"]["value"] not in (
        None,
        r["dimensionality"],
    ):
        issues.append("Documented dimensionality correction")
    if any(c.get("provisional") for c in claims) and not good:
        issues.append("Review evidence match")
    r["verification_status"] = (
        "conflicting"
        if conflict
        else (
            "verified"
            if core <= good and not issues
            else (
                "partial"
                if good
                else (
                    "provisional"
                    if any(c.get("provisional") for c in claims)
                    else "requires_manual_review" if issues else "unverified"
                )
            )
        )
    )
    r["last_verified"] = max((vals[k]["verified_at"] for k in good), default=None)
    for k in ("verification_status", "last_verified"):
        if r[k] is not None:
            prov[k] = dict(
                status="inferred", source="Active scoped evidence", confidence="high"
            )


def families(datasets, definitions, scoped, legacy):
    result = index(definitions, "family_id")
    assigned = {}
    for fid, f in result.items():
        ev = resolve(scoped.get(("family", fid), [])).get("members")
        if f.get("evidence_id"):
            require(
                ev
                and ev["status"] == "verified_present"
                and set(ev["value"]) == set(f["members"])
                and any(
                    x["evidence_id"] == f["evidence_id"]
                    and x["status"] == "verified_present"
                    for x in ev["history"]
                ),
                fid,
            )
            f["verification_status"] = "verified"
        else:
            f.update(evidence_id=None, verification_status="provisional")
        for did in f["members"]:
            require(did in datasets and did not in assigned, did)
            assigned[did] = fid
    cross = {}
    for did, d in datasets.items():
        old = legacy.get(did, uid("f", did))
        fid = assigned.get(did, old)
        if fid != old:
            cross[old] = fid
        if did not in assigned:
            require(fid not in result, "Reserved family ID")
            result[fid] = dict(
                family_id=fid,
                name=d["dataset_name"],
                members=[did],
                verification_status="provisional",
                evidence_id=None,
            )
        d["dataset_family_id"] = fid
    return result, cross


def attach_tasks(tasks, subsets, releases, extra, claims):
    for t in extra:
        require(
            t["release_id"] in releases
            and t["objective"].strip()
            and re.match("https?://", t["source"]),
            t,
        )
        tasks.append(dict(t, subset_id=None))
    lookup = index(tasks, "task_id")
    for t in tasks:
        t["subset_ids"] = []
    index(subsets, "subset_id")
    for s in subsets:
        t = lookup.get(s["task_id"])
        require(t and t["release_id"] == s["release_id"] and s["name"].strip(), s)
        if "evidence_id" in s:
            c = claims.get(s["evidence_id"])
            require(
                c
                and c["target_id"] in [s["release_id"], s["task_id"], s["subset_id"]]
                and c["source_url"] == s["evidence_url"],
                s,
            )
        else:
            require(re.match("https?://", s["evidence_url"]), s)
        t["subset_ids"].append(s["subset_id"])
        t["subset_id"] = t["subset_ids"][0]
    return lookup


def coverage(rows):
    out = {}
    for k in rows[0]:
        counts = Counter()
        for r in rows:
            state = (
                r["field_level_provenance"]
                .get(k, {})
                .get(
                    "status", "inferred" if k == "field_level_provenance" else "unknown"
                )
            )
            if state != "conflicting" and (
                r[k] in [None, "", "NA", "N/A", []]
                or k in unknown
                and unknown[k] in r[k]
            ):
                state = "unknown"
            counts["verified" if state == "verified_present" else state] += 1
        out[k] = {
            s: dict(count=counts[s], percent=round(100 * counts[s] / len(rows), 2))
            for s in ["verified", "inferred", "reported", "conflicting", "unknown"]
        }
    return out


def reconcile_pages(pages, manifest, redirects):
    old = read(manifest) if Path(manifest).exists() else {}
    for a, b in redirects.items():
        require(
            all(re.fullmatch("[A-Za-z0-9_-]+", i) for i in [a, b])
            and f"dataset-cards/{b}.md" in pages
            and f"dataset-cards/{a}.md" not in pages,
            a,
        )
        pages[f"dataset-cards/{a}.md"] = (
            f"# Retired identifier\n\n[Current record]({b}.md)\n"
        )
    for name in old.keys() | pages.keys():
        p = Path(name)
        require(
            re.fullmatch(r"(dataset-cards/[\w-]+|browse/by-[\w-]+/README)\.md", name)
            and all(
                not q.is_symlink()
                and (
                    not q.exists()
                    or q.resolve(strict=True) == Path.cwd().resolve(strict=True) / q
                )
                for q in (p, *p.parents)
            ),
            name,
        )
        if p.exists() and name in pages and p.read_bytes() != pages[name].encode():
            require(
                name in old and sha256(p.read_bytes()).hexdigest() == old[name],
                "Edited or unmanaged document: " + name,
            )
    for name in old.keys() - pages.keys():
        p = Path(name)
        if p.exists() and sha256(p.read_bytes()).hexdigest() == old[name]:
            p.unlink()
    for name, body in pages.items():
        write(name, body)
    write(manifest, {n: sha256(pages[n].encode()).hexdigest() for n in sorted(pages)})
