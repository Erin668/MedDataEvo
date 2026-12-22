"""Dermatology views of the scoped ledger, without pooling candidate releases."""

import json
from collections import Counter, defaultdict
from pathlib import Path
from pipeline import read, write

LEDGER = "data/verified/dermatology.json"
EXPORT = "data/exports/dermatology_"
KEYS = "publication_year release_year homepage_url paper_url medical_specialty imaging_modality anatomical_region organ disease number_of_patients number_of_images annotation_type annotation_granularity input_structure output_structure sample_representation original_tasks subsequent_tasks original_data_source access_type licence".split()
MAPPING = dict(
    task="original_tasks",
    diseases="disease",
    modality="imaging_modality",
    structure="anatomical_region",
    year="release_year",
    name="dataset_name",
    samples="number_of_images",
    url="homepage_url",
)


def lines(name, items):
    write(
        EXPORT + name + ".jsonl",
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in items),
    )


def flat(x):
    return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)


def render(t, table, show, export):
    if not Path(LEDGER).exists():
        return {}
    ledger = read(LEDGER)
    byid = {r["release_id"]: r for r in t["release"]}
    sources = {s["upstream_record_id"]: s for s in t["evidence"]}
    tasks = {v["task_id"]: v for v in t["task"]}
    byrelease = defaultdict(list)
    claims = read("data/verified/claims.json")
    for c in claims:
        byrelease[c["target_id"]].append(c)
    details = defaultdict(list)
    extra = {}
    for task in ledger["tasks"]:
        assert tasks[task["task_id"]]["release_id"] == task["release_id"]
        assert tasks[task["task_id"]]["objective"] == task["objective"]
        details[task["release_id"]].append(task)
    outputs = []
    changes = []
    summary = []
    limits = []
    trace = []
    data = read("data/verified/isic_overlap.json")
    groups = defaultdict(list)
    for x in ledger["records"]:
        rid = x["release_id"]
        r = byid[rid]
        raw = [sources[i] for i in r["upstream_record_id"]]
        original = raw[0]["original_metadata"]
        key = x.get("counting_group", rid)
        groups[key].append(rid)
        active = {
            k: p
            for k, p in r["field_level_provenance"].items()
            if p["status"] == "verified_present"
            and k != "dataset_family_id"
            and p["source"].startswith("http")
        }
        verified = {k: r[k] for k in active}
        field_urls = {
            k: sorted(
                {
                    h["source"]
                    for h in v.get("history", [v])
                    if h["status"] == "verified_present"
                }
            )
            for k, v in active.items()
        }
        checks = x["checks"]
        status = "unresolved" if not checks else r["verification_status"]
        if status == "unresolved":
            assert not verified
            limits.append([original["name"], rid, x["limitations"]])
        else:
            assert verified
        for c in checks:
            if "claim_ref" in c:
                assert any(
                    a["evidence_id"] == c["claim_ref"] and a["source_url"] == c["url"]
                    for a in byrelease[rid]
                )
        scoped = [c for c in checks if c.get("fields")]
        item = dict(
            **x,
            dataset_name=r["dataset_name"],
            dataset_id=r["dataset_id"],
            review_status=status,
            original=original,
            source_occurrences=[
                dict(id=s["upstream_record_id"], url=s["upstream_url"]) for s in raw
            ],
            verified_fields=verified,
            field_evidence=field_urls,
            unverified_fields=[k for k in KEYS if k not in verified],
            tasks=details[rid],
            lineage=[
                e
                for e in ledger["links"]
                if rid in [e["source_release_id"], e["target_release_id"]]
            ],
        )
        outputs.append(item)
        for k in x.get("corrections", []):
            dest = MAPPING[k]
            value = verified.get(dest)
            refs = field_urls.get(dest, [])
            if value is None:
                if k == "diseases" and x["group"] == "mixed benchmark":
                    value = "No disease specific to this row; DVDM is a modality class"
                    refs = [x["homepage"]]
                elif k == "samples":
                    value = "Component counts only: " + flat(
                        [
                            c["fields"]
                            for c in scoped
                            if any(j.startswith("SD-") for j in c["fields"])
                        ]
                    )
                    refs = [
                        c["url"]
                        for c in scoped
                        if any(j.startswith("SD-") for j in c["fields"])
                    ]
                elif k == "url":
                    value = x["homepage"]
                    refs = [value]
                else:
                    raise ValueError((rid, k))
            assert refs
            changes.append(
                [
                    rid,
                    original["name"],
                    k,
                    flat(original[k]),
                    dest,
                    flat(value),
                    " | ".join(refs),
                    x["scope"],
                    x["limitations"],
                ]
            )
        dates = [verified.get(k, "—") for k in ["release_year", "publication_year"]]
        card = f"[{show(r['dataset_name'])}](../dataset-cards/{rid}.md)"
        summary.append(
            [
                card,
                rid[-6:],
                x["group"],
                *dates,
                verified.get("number_of_patients", "—"),
                verified.get("number_of_images", "—"),
                status,
            ]
        )
        body = (
            "\n## Dermatology review\n\n" + x["scope"] + " " + x["limitations"] + "\n\n"
        )
        body += "[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)\n\n"
        if verified:
            body += table(
                ["Checked field", "Value", "Evidence"],
                [
                    [
                        k.replace("_", " "),
                        show(v),
                        " ".join(f"[{i}]({u})" for i, u in enumerate(field_urls[k], 1)),
                    ]
                    for k, v in verified.items()
                    if k in KEYS
                ],
            )
        for c in scoped:
            body += (
                "\n- [Source]("
                + c["url"]
                + ") "
                + show(c["description"])
                + " "
                + show(flat(c["fields"]))
                + "\n"
            )
        if x["group"] == "challenge":
            body += "\n### Official evaluation tracks\n\n"
        if details[rid]:
            body += "\n" + task_table(details[rid], table)
        extra[rid] = body
        trace.append(
            f"- {card} ({rid[-6:]}) — {x['scope']} {x['limitations']} "
            + " ".join(
                f"[{n}]({u})"
                for n, u in enumerate(dict.fromkeys(c["url"] for c in checks), 1)
            )
        )
    lines("verified", outputs)
    links = list(ledger["links"])
    for e in links:
        assert e["source_release_id"] in extra and e["target_release_id"] in extra
    for m in data["intersections"]:
        if not m["normalized"]:
            continue
        labels = [m["left"], m["right"]]
        links.append(
            dict(
                relationship_type="overlaps_with",
                scope="Classification partition ID comparison",
                source_release_id=groups["ISIC " + labels[0][:4]][0],
                target_release_id=groups["ISIC " + labels[1][:4]][0],
                verification_status="verified",
                evidence_urls=[data["manifests"][k]["url"] for k in labels],
                evidence_description="Exact image names and sensitivity analysis stripping only the _downsampled suffix.",
                **m,
            )
        )
    lines("lineage", links)
    export(
        EXPORT + "corrections.csv",
        [
            [
                "release_id",
                "inventory_name",
                "source_field",
                "original_value",
                "destination_field",
                "reviewed_value",
                "evidence_urls",
                "scope",
                "qualification",
            ]
        ]
        + changes,
    )
    counted = Counter(x["group"] for x in outputs)
    n = len(outputs)
    bad = len(limits)
    stats = dict(
        screened=n,
        source_rows=sum(
            len([s for s in x["source_occurrences"] if "datasets.json" in s["url"]])
            for x in outputs
        ),
        dataset_ids=len({x["dataset_id"] for x in outputs}),
        partially_verified=sum(x["review_status"] == "partial" for x in outputs),
        fully_verified=sum(
            byid[x["release_id"]]["verification_status"] == "verified" for x in outputs
        ),
        unresolved_identity=bad,
        corrected=len({c[0] for c in changes}),
        correction_rows=len(changes),
        split_editions=sum(len(v) > 1 for v in details.values()),
        isic_tasks=len(ledger["tasks"]),
        merged=0,
        groups=dict(counted),
        verified_release_dates=sum(
            "release_year" in x["verified_fields"] for x in outputs
        ),
        verified_publication_dates=sum(
            "publication_year" in x["verified_fields"] for x in outputs
        ),
        documented_subsequent_uses=sum(
            "subsequent_tasks" in x["verified_fields"] for x in outputs
        ),
    )
    write("analysis/dermatology/statistics.json", stats)
    header = f"""# Dermatology verification audit

[Inventory](../data/exports/dermatology_verified.jsonl) · [Corrections](../data/exports/dermatology_corrections.csv) · [Lineage](../data/exports/dermatology_lineage.jsonl) · [Evolution](dermatology_evolution.md) · [Statistics](../analysis/dermatology/statistics.json)

The review covered **{stats['source_rows']} JSON rows, {n} release candidates and {stats['dataset_ids']} dataset IDs**. Source observations were matched to their paired Markdown rows. Repeated references to the same cohort remain separate for provenance.

| Outcome | Count |
|---|---:|
| Records with checked fields | {n-bad} |
| Fully verified releases | {stats['fully_verified']} |
| Identities requiring resolution | {bad} |
| Records with corrections or scope refinements | {stats['corrected']} |
| Correction rows | {len(changes)} |
| Multi-track ISIC editions | {stats['split_editions']} |
| ISIC task records across five editions | {stats['isic_tasks']} |
| Release merges | 0 |
| Checked release / publication dates | {stats['verified_release_dates']} / {stats['verified_publication_dates']} |
| Candidates with a cited subsequent use | {stats['documented_subsequent_uses']} |

## Selection and interpretation

We audited every Dermoscopy entry, screened names, URLs, anatomy, disease and modality for skin, melanoma and wound terms, then checked mixed benchmarks for documented skin components. General anatomy and incidental disease strings require evidence of a relevant cohort or task. Coverage is bounded by the pinned inventory and discoverable documentation. Mixed benchmarks, veterinary slides and mouse imaging are separate strata. Corrections include expanded task descriptions and unit clarifications. No raw field was overwritten.

An em dash means unverified at the release level. The publication date refers to the named paper or first cited report and can be a preprint. Release means a dated edition, deposit or explicitly documented availability. Counts tied to a particular version, component or partition appear on cards. No pooled image or patient total is valid here. A single paper or repository licence never automatically grants access to all source images.

## Candidates

"""
    plot_overlap(data)
    report = header + table(
        [
            "Card",
            "ID suffix",
            "Scope",
            "Release",
            "Paper",
            "Patients",
            "Images",
            "Review",
        ],
        summary,
    )
    report += "\n## Unresolved identity\n\n" + table(
        ["Inventory name", "Release ID", "Reason"], limits
    )
    report += (
        "\n## ISIC tasks\n\nCounts describe training targets, not individual pixel decisions. Repeated pool names identify shared task inputs. Different pool names do not guarantee disjointness.\n\n"
        + task_table(ledger["tasks"], table)
    )
    report += "\n## Classification overlap\n\n![Shared identifiers](../assets/figures/dermatology_overlap.svg)\n\n[Manifest URLs, hashes and all pairwise comparisons](../data/verified/isic_overlap.json). The comparison uses image identifiers only. No exact match with 2020 was found in these tables. This does not rule out alternate names, visually similar images or shared patients. A [published analysis](https://pubmed.ncbi.nlm.nih.gov/34852988/) also reports cross-partition duplication. The second column of counts removes a terminal `_downsampled` from filenames. These additional matches require separate interpretation. Neither procedure proves pixel equality, patient identity or absence of other reuse. Unlisted pairs had zero matches under both rules. The 2018 validation set and spatial tracks were outside this CSV comparison. The 2020 archive flags 425 duplicate entries independently.\n\n"
    report += table(
        ["Partition A", "Partition B", "Exact IDs", "After suffix removal"],
        [
            [x["left"], x["right"], x["common"], x["normalized"]]
            for x in data["intersections"]
            if x["normalized"]
        ],
    )
    report += "\n## Evidence and limits by record\n\n" + "\n".join(trace)
    report += "\n\n## Screened exclusions\n\n" + "\n".join(
        f"- [{show(byid[e['release_id']]['dataset_name'])}]({e['reference']}) · {e['release_id']} — {e['reason']}"
        for e in ledger["excluded"]
    )
    report += "\n\n## Reproduction\n\nRun `python scripts/pipeline.py` offline and `python -m unittest discover -s tests -v`. The optional network command `python scripts/check_isic_overlap.py` reads only public tables and regenerates aggregate ID intersections. Review changed checksums before accepting a new snapshot. No image, individual metadata row or patient identifier is distributed.\n"
    report += "\n## Component-level lineage\n\n" + table(
        ["Source", "Relation", "Target", "Scope"],
        [
            [
                f"[{byid[e['source_release_id']]['dataset_name']}]({e['evidence_url']})",
                e["relationship_type"],
                byid[e["target_release_id"]]["dataset_name"],
                e["scope"],
            ]
            for e in ledger["links"]
        ],
    )
    write("docs/dermatology_verification_report.md", report)
    write(
        "docs/dermatology_evolution.md",
        Path("scripts/dermatology_evolution.in").read_text("utf8"),
    )
    return extra


def task_table(tasks, table):
    return table(
        [
            "Pool / track",
            "Task",
            "Input",
            "Output",
            "Train",
            "Val",
            "Test",
            "Training annotations",
            "Terms",
        ],
        [
            [
                f"[{x['image_pool']} / {x['code']}]({x['evidence_urls'][0]})",
                f"[{x['objective']}]({x['evidence_urls'][1]})",
                x["input_structure"],
                x["output_structure"],
                x["training_images"],
                x["validation_images"] or "—",
                x["test_images"],
                str(x["training_annotations"]) + " " + x["annotation_unit"],
                x["licence"],
            ]
            for x in tasks
        ],
    )


def plot_overlap(data):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    matplotlib.rcParams.update(
        {"svg.hashsalt": "meddataevo", "font.family": "DejaVu Sans", "pdf.fonttype": 42}
    )
    a = sorted(
        [v for v in data["intersections"] if v["normalized"]],
        key=lambda x: x["normalized"],
    )
    fig, ax = plt.subplots(figsize=(10, 5.4), layout="constrained")
    ys = range(len(a))
    ax.barh(
        ys, [v["common"] for v in a], color="#11688c", label="Exact ID", height=0.63
    )
    ax.barh(
        ys,
        [v["normalized"] - v["common"] for v in a],
        left=[v["common"] for v in a],
        color="#df9224",
        label="Additional suffix matches",
        height=0.63,
    )
    ax.set_yticks(list(ys), [x["left"] + "  /  " + x["right"] for x in a], fontsize=9)
    for i, x in enumerate(a):
        ax.text(
            x["normalized"] + 100,
            i,
            format(x["normalized"], ","),
            va="center",
            fontsize=9,
        )
    ax.set_xlim(0, 11600)
    ax.set_xlabel("Shared image identifiers after suffix normalization")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: format(int(x), ",")))
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=6)
    ax.legend(loc="lower right", frameon=False)
    ax.set_title(
        "ISIC classification partitions with matching image IDs",
        loc="left",
        pad=14,
        weight="bold",
    )
    Path("assets/figures").mkdir(parents=True, exist_ok=True)
    for suffix in ["svg", "png", "pdf"]:
        fig.savefig(
            "assets/figures/dermatology_overlap." + suffix,
            dpi=180,
            metadata=(
                {"CreationDate": None, "ModDate": None}
                if suffix == "pdf"
                else {"Date": None} if suffix == "svg" else {}
            ),
        )
    plt.close(fig)
