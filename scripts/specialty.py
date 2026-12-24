"""Render specialty reviews without pooling task counts or candidate mirrors."""

import json
from collections import Counter, defaultdict
from pathlib import Path
from pipeline import read, write, uid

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


def chart(counts, subject):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with plt.rc_context(
        {
            "svg.hashsalt": "eyes" if subject == "ophthalmology" else subject,
            "pdf.fonttype": 42,
            "font.family": "DejaVu Sans",
        }
    ):
        fig, ax = plt.subplots(figsize=(8, 4.5))
        items = counts.most_common()[::-1]
        bars = ax.barh(
            [k.title() for k, v in items],
            [v for k, v in items],
            color=["#126b70" if k == subject else "#597190" for k, v in items],
            height=0.64,
        )
        ax.bar_label(bars, padding=5)
        ax.set_xlabel(
            "Screened records, including external registrations"
            if subject == "chest_xray"
            else "Imported release records (including unresolved matches)"
        )
        ax.set_title(
            f"{subject.replace('_',' ').title().replace('Xray','X-ray').replace('Chest Ct','Chest CT').replace('Abdominal Ct','Abdominal CT').replace('Brain Mri','Brain MRI')} screening by scope",
            loc="left",
            weight="bold",
            pad=14,
        )
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="x", alpha=0.18)
        ax.margins(x=0.1)
        fig.tight_layout()
        for fmt in ["svg", "pdf", "png"]:
            fig.savefig(
                f"assets/figures/{subject}_scope." + fmt,
                dpi=180,
                metadata=(
                    {"CreationDate": None, "ModDate": None}
                    if fmt == "pdf"
                    else {"Date": None} if fmt == "svg" else {}
                ),
            )
        plt.close(fig)


def render(t, table, show, export, subject, scope_text, scope_rules):
    LEDGER = f"data/verified/{subject}.json"
    PREFIX = f"data/exports/{subject}_"
    keys = (
        FIELDS
        + [
            "dataset_name",
            "representation",
            "supervision",
            "target_capabilities",
            "sample_representation",
        ]
        + (
            ["number_of_qa_pairs", "number_of_annotators", "official_split"]
            if subject
            in (
                "pathology",
                "endoscopy",
                "chest_xray",
                "chest_ct",
                "abdominal_ct",
                "brain_mri",
            )
            else []
        )
    )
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
                if c["source_url"] not in evidence.setdefault(k, []):
                    evidence[k].append(c["source_url"])
        if evidence:
            for field in (
                "dataset_name",
                "representation",
                "supervision",
                "target_capabilities",
                "sample_representation",
            ):
                prov = r["field_level_provenance"].get(field, {})
                if prov.get("status") == "verified_present" and prov.get("evidence_id"):
                    evidence.setdefault(field, [prov["source"]])
                    if prov["source"] not in x["sources"]:
                        x["sources"].append(prov["source"])
        fields = {k: r[k] for k in evidence}
        for a in raw:
            for src, k in MAP.items():
                if (
                    k not in fields
                    or a["original_metadata"].get("section")
                    == "Independent chest radiography sources"
                ):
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
                    task,
                    task_id=tid if supported else None,
                    source_url=task.get("evidence_url", x["sources"][0]),
                )
            )
        if len(detail) > 1 and fields.get("original_tasks"):
            split.append((name, len(detail)))
        status = (
            "excluded"
            if x["group"] == "excluded"
            else (
                "partial"
                if fields
                else "component_only" if x.get("component") else "unresolved"
            )
        )
        if status == "partial" and r["verification_status"] == "verified":
            status = "fully_verified"
        missing = [k for k in keys if k not in fields]
        rows.append(
            dict(
                release_id=rid,
                name=x["name"],
                group=x["group"],
                status=status,
                original_records=raw,
                verified_fields=fields,
                field_evidence=evidence,
                **(
                    {
                        "claim_ids": x["claims"],
                        "review_methods": {
                            cid: claims[cid]["verification_method"]
                            for cid in x["claims"]
                        },
                    }
                    if subject == "brain_mri"
                    else {}
                ),
                task_records=detail if fields else [],
                context_only=x.get("context_only"),
                context_tasks=detail if not fields else [],
                source_urls=x["sources"],
                notes=x["note"],
                documented_uses=x.get("uses", []),
                unchecked_or_inapplicable=missing,
                lineage=links[rid],
                **(
                    {"observations": x["observations"]} if x.get("observations") else {}
                ),
                **(
                    {"verified_component": x["component"]} if x.get("component") else {}
                ),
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
            f"\n## {subject.replace('_',' ').title().replace('Xray','X-ray').replace('Chest Ct','Chest CT').replace('Abdominal Ct','Abdominal CT').replace('Brain Mri','Brain MRI')} screening\n\n"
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
        if x.get("component"):
            component = x["component"]
            description = ", ".join(
                key + " " + str(value)
                for key, value in component.items()
                if key not in ["scope", "url"]
            )
            body += (
                f"[{component['scope']}]({component['url']}) — {description}" + "\n\n"
            )
        if x.get("observations"):
            body += (
                table(
                    ["Reported subset", "Unit", "Count"],
                    [
                        [show(v["scope"]), v["unit"], v["count"]]
                        for v in x["observations"]
                    ],
                )
                + "\n"
            )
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
        for use in (
            x.get("uses", [])
            if subject
            in (
                "pathology",
                "endoscopy",
                "chest_xray",
                "chest_ct",
                "abdominal_ct",
                "brain_mri",
            )
            else []
        ):
            body += f"- [Documented use]({use['url']}) — {use['task']}\n"
        for e in links[rid]:
            if not e.get("to_release"):
                body += f"- [{e['source_collection']}]({e['source_url']}) — {e['description']}\n"
                continue
            body += f"- [{e['relation']}]({e['to_release']}.md) — {e['description']} [Source]({e['source_url']})\n"
        cards[rid] = (
            body
            + f"\n[Methods and open questions](../docs/{subject}_verification_report.md)\n"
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
        fully_verified=counts.pop("fully_verified", 0),
        **counts,
        changed_records=len(corrected),
        changed_fields=len(changes),
        multi_task_records=len(split),
        task_views=sum(n for _, n in split),
        merged=0,
        coverage={k: sum(k in x["verified_fields"] for x in rows) for k in keys},
    )
    if subject == "chest_xray":
        stats["registered_rows"] = sections["Independent chest radiography sources"]
        stats["imported_rows"] = stats["source_rows"] - stats["registered_rows"]
    write(f"analysis/{subject}/statistics.json", stats)
    chart(groups, subject)
    extra = (
        f"{counts['component_only']} component-only records, "
        if counts["component_only"]
        else ""
    )
    report = (
        f"""# {subject.replace('_',' ').title().replace('Xray','X-ray').replace('Chest Ct','Chest CT').replace('Abdominal Ct','Abdominal CT').replace('Brain Mri','Brain MRI')} verification audit

[Evolution]({subject}_evolution.md) · [Field evidence](../{PREFIX}verified.jsonl) · [Changes](../{PREFIX}corrections.csv) · [Lineage](../{PREFIX}lineage.jsonl) · [Statistics](../analysis/{subject}/statistics.json)

Screened {stats['source_rows']} imported JSON rows representing {len(rows)} release records. README copies are excluded from the denominator. {scope_text}

**{counts['partial']} partial reviews, {extra}{counts['unresolved']} unresolved, {counts['excluded']} excluded, {stats['fully_verified']} fully verified.** A partial review establishes individual fields only. {len(corrected)} records have {len(changes)} changed field comparisons including terminology normalization, missing values and exclusions. {len(split)} releases have {stats['task_views']} separate original task views. No release was physically split or merged.

![Scope](../assets/figures/{subject}_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. {scope_rules}Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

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
    if subject in (
        "pathology",
        "endoscopy",
        "chest_xray",
        "chest_ct",
        "abdominal_ct",
        "brain_mri",
    ):
        report += (
            "\n## Reported partitions and annotation counts\n\nCounts may overlap or disagree with a published total. Each row retains its original scope.\n\n"
            + table(
                ["Record", "Scope", "Unit", "Count"],
                [
                    [f"[{r['name']}]({v['url']})", v["scope"], v["unit"], v["count"]]
                    for r in rows
                    for v in r.get("observations", [])
                ],
            )
        )
    if subject == "brain_mri":
        report += "\n## Outstanding release identities\n\n" + table(
            ["Imported record", "Reason"],
            [[r["name"], r["notes"]] for r in rows if r["status"] == "unresolved"],
        )
        report += "\n## Subsequent research uses\n\n" + table(
            ["Resource", "Reported use"],
            [
                [r["name"], f"[{v['task']}]({v['url']})"]
                for r in rows
                for v in r["documented_uses"]
            ],
        )
    if subject == "pathology":
        parts = {}
        for row in rows:
            a = row.get("verified_component")
            if a and "subjects" in a and "images" in a:
                parts[a["url"]] = [
                    f"[{row['name']}]({a['url']})",
                    a["subjects"],
                    a["images"],
                    a["licence"],
                    a["access"],
                    a.get("caveat", ""),
                ]
        report += "\n## Pathology download rows by distinct TCIA source\n\n" + table(
            ["Collection view", "Subjects", "Images", "Licence", "Access", "Caveat"],
            parts.values(),
        )
    if subject == "chest_xray":
        report = report.replace(
            f"{stats['source_rows']} imported JSON rows",
            f"{stats['imported_rows']} imported rows and {stats['registered_rows']} independently registered resources",
        ).replace("Imported rows", "Source rows")
        report += "\n## Subsequent research uses\n\n" + table(
            ["Source", "Documented use"],
            [
                [r["name"], f"[{v['task']}]({v['url']})"]
                for r in rows
                for v in r["documented_uses"]
            ],
        )
    write(f"docs/{subject}_verification_report.md", report)
    write(
        f"docs/{subject}_evolution.md",
        Path(f"scripts/{subject}_evolution.in").read_text(encoding="utf8"),
    )
    return cards
