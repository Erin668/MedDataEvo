"""Render the eye review without pooling task counts or candidate mirrors."""

import json
from collections import Counter, defaultdict
from pathlib import Path
from pipeline import read, write, uid

LEDGER = "data/verified/ophthalmology.json"
PREFIX = "data/exports/ophthalmology_"
FIELDS = "publication_year release_year medical_specialty anatomical_region disease imaging_modality number_of_patients number_of_images number_of_volumes number_of_frames number_of_videos input_structure output_structure annotation_type annotation_granularity original_tasks original_data_source subsequent_tasks access_type licence".split()
MAP = dict(
    modality="imaging_modality",
    structure="anatomical_region",
    diseases="disease",
    task="original_tasks",
    year="release_year",
    samples="number_of_images",
    url="homepage_url",
)


def chart(counts):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with plt.rc_context(
        {"svg.hashsalt": "eyes", "pdf.fonttype": 42, "font.family": "DejaVu Sans"}
    ):
        fig, ax = plt.subplots(figsize=(8, 4.5))
        items = counts.most_common()[::-1]
        bars = ax.barh(
            [k.title() for k, v in items],
            [v for k, v in items],
            color=["#126b70" if k == "ophthalmology" else "#597190" for k, v in items],
            height=0.64,
        )
        ax.bar_label(bars, padding=5)
        ax.set_xlabel("Imported release records (including unresolved matches)")
        ax.set_title(
            "Ophthalmology screening by scope", loc="left", weight="bold", pad=14
        )
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="x", alpha=0.18)
        ax.margins(x=0.1)
        fig.tight_layout()
        for fmt in ["svg", "pdf", "png"]:
            fig.savefig(
                "assets/figures/ophthalmology_scope." + fmt,
                dpi=180,
                metadata=(
                    {"CreationDate": None, "ModDate": None}
                    if fmt == "pdf"
                    else {"Date": None} if fmt == "svg" else {}
                ),
            )
        plt.close(fig)


def render(t, table, show, export):
    if not Path(LEDGER).exists():
        return {}
    d = read(LEDGER)
    byid = {r["release_id"]: r for r in t["release"]}
    claims = {c["evidence_id"]: c for c in read("data/verified/claims.json")}
    tasks = {x["task_id"] for x in t["task"]}
    sources = {s["upstream_record_id"]: s for s in t["evidence"]}
    cards, rows, changes, summary, split = {}, [], [], [], []
    groups, sections = Counter(), Counter()
    corrected = set()
    links = defaultdict(list)
    for e in d["edges"]:
        links[e["from_release"]].append(e)
    for x in d["records"]:
        rid = x["release_id"]
        r = byid[rid]
        raw = [
            sources[i]
            for i in r["upstream_record_id"]
            if isinstance(sources[i]["original_metadata"], dict)
        ]
        sections.update(
            a["original_metadata"]["section"].replace("\u200d", "").strip() for a in raw
        )
        groups[x["group"]] += 1
        evidence = {}
        for cid in x.get("claims", []):
            c = claims[cid]
            assert c["target_id"] == rid
            for k, v in c["verified_fields"].items():
                assert (
                    r[k] == v
                    and r["field_level_provenance"][k]["status"] == "verified_present"
                )
                evidence[k] = [c["source_url"]]
        fields = {k: r[k] for k in evidence}
        for a in raw:
            for src, k in MAP.items():
                if k not in fields:
                    continue
                old = a["original_metadata"].get(src)
                if str(old) == show(fields[k]):
                    continue
                corrected.add(rid)
                changes.append(
                    [
                        rid,
                        x["name"],
                        a["upstream_record_id"],
                        src,
                        old,
                        k,
                        show(fields[k]),
                        evidence[k][0],
                    ]
                )
        name = show(x["name"])
        detail = []
        for task in x["tasks"]:
            objective = task["objective"]
            tid = uid("t", rid, "original", objective)
            supported = objective in fields.get("original_tasks", [])
            if supported:
                assert tid in tasks
            detail.append(
                dict(
                    task, task_id=tid if supported else None, source_url=x["sources"][0]
                )
            )
        if len(detail) > 1 and fields.get("original_tasks"):
            split.append((name, len(detail)))
        status = (
            "excluded"
            if x["group"] == "excluded"
            else "partial" if fields else "unresolved"
        )
        missing = [k for k in FIELDS if k not in fields]
        rows.append(
            dict(
                release_id=rid,
                name=x["name"],
                group=x["group"],
                status=status,
                original_records=raw,
                verified_fields=fields,
                field_evidence=evidence,
                task_records=detail if fields else [],
                context_only=x.get("context_only"),
                context_tasks=detail if not fields else [],
                source_urls=x["sources"],
                notes=x["note"],
                documented_uses=x.get("uses", []),
                unchecked_or_inapplicable=missing,
                lineage=links[rid],
            )
        )
        refs = " ".join(f"[{i}]({url})" for i, url in enumerate(x["sources"], 1))
        tasktext = " · ".join(
            show(v["objective"])
            + (" (" + show(v["scope"]) + ")" if v.get("scope") else "")
            for v in detail
        )
        summary.append(
            [
                f"[{name}](../dataset-cards/{rid}.md)",
                x["group"],
                status,
                len(fields),
                show(x["note"]) if x["note"] else tasktext,
                refs,
            ]
        )
        body = (
            "\n## Ophthalmology screening\n\n"
            + (
                x["group"].title()
                if x["group"] == status
                else x["group"].title() + " · " + status
            )
            + " · "
            + (refs or "Source not established")
            + "\n\n"
        )
        if x["note"]:
            body += x["note"] + "\n\n"
        if detail:
            body += (
                ("Task scope" if fields else "Reference only, pending identity review")
                + "\n\n"
                + table(
                    ["Objective", "Annotation", "Sample scope"],
                    [
                        [
                            show(v["objective"]),
                            show(v.get("annotation")),
                            show(v.get("scope")),
                        ]
                        for v in detail
                    ],
                )
                + "\n"
            )
        for e in links[rid]:
            body += f"- [{e['relation']}]({e['to_release']}.md) — {e['description']} [Source]({e['source_url']})\n"
        cards[rid] = (
            body
            + "\n[Methods and open questions](../docs/ophthalmology_verification_report.md)\n"
        )
    for name, data in [("verified", rows), ("lineage", d["edges"])]:
        write(
            PREFIX + name + ".jsonl",
            "".join(json.dumps(a, ensure_ascii=False) + "\n" for a in data),
        )
    export(
        PREFIX + "corrections.csv",
        [
            [
                "release_id",
                "name",
                "source_id",
                "imported_field",
                "original",
                "reviewed_field",
                "reviewed_value",
                "source_url",
            ]
        ]
        + changes,
    )
    counts = Counter(x["status"] for x in rows)
    stats = dict(
        screened=len(rows),
        source_rows=sum(sections.values()),
        sections=sections,
        groups=groups,
        fully_verified=0,
        **counts,
        changed_records=len(corrected),
        changed_fields=len(changes),
        multi_task_records=len(split),
        task_views=sum(n for _, n in split),
        merged=0,
        coverage={k: sum(k in x["verified_fields"] for x in rows) for k in FIELDS},
    )
    write("analysis/ophthalmology/statistics.json", stats)
    chart(groups)
    report = (
        f"""# Ophthalmology verification audit

[Evolution](ophthalmology_evolution.md) · [Field evidence](../{PREFIX}verified.jsonl) · [Changes](../{PREFIX}corrections.csv) · [Lineage](../{PREFIX}lineage.jsonl) · [Statistics](../analysis/ophthalmology/statistics.json)

Screened {stats['source_rows']} imported JSON rows representing {len(rows)} release records. README copies are excluded from the denominator. The scope includes all Fundus Photography and OCT entries, cross-category matches by title, anatomy or condition, and coalesced occurrences of the same records.

**{counts['partial']} partial reviews, {counts['unresolved']} unresolved, {counts['excluded']} excluded, 0 fully verified.** A partial review establishes individual fields only. {len(corrected)} records have {len(changes)} changed field comparisons including terminology normalization, missing values and exclusions. {len(split)} releases have {stats['task_views']} separate original task views. No release was physically split or merged.

![Scope](../assets/figures/ophthalmology_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. Candidate, mixed and component records carry context separately from verified fields. Adjacent material includes eye attributes and cell cultures. The excluded OCT entry images the esophagus.

Read counts at the stated level. A participant may contribute two eyes, repeated visits, multiple volumes and many slices. A mask can encode many structures. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

"""
        + table(["Category", "Imported rows"], sections.most_common())
        + "\n## Fields with direct evidence\n\n"
        + table(["Field", "Records"], stats["coverage"].items())
        + "\n## Review register\n\nFollow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.\n\n"
        + table(
            ["Record", "Scope", "Status", "Fields", "Notes or tasks", "Sources"],
            summary,
        )
    )
    write("docs/ophthalmology_verification_report.md", report)
    write(
        "docs/ophthalmology_evolution.md",
        Path("scripts/ophthalmology_evolution.in").read_text(encoding="utf8"),
    )
    return cards
