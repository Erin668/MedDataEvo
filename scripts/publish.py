"""Generate inventories, cross-tabulations and a dated coverage profile."""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from urllib.parse import quote
import csv
import json
import re

from pipeline import axes, unknown, vocab, write, read, schema

labels = {k: v for axis in axes.values() for k, v in vocab(axis).items()}
dims = dict(
    year="release_year",
    representation="representation",
    supervision="supervision",
    capability="target_capabilities",
    modality="imaging_modality",
    specialty="medical_specialty",
    task="reported_task",
    organ="organ",
    anatomy="reported_anatomy",
    condition="reported_condition",
    procedure="clinical_procedure",
    annotation="annotation_type",
    access="access_type",
    licence="licence",
)


def show(x):
    if isinstance(x, list):
        return ", ".join(show(i) for i in x) or "Unknown"
    if x is None:
        return "Unknown"
    return (
        str(x)
        .replace("|", "&#124;")
        .replace("<", "&lt;")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("\n", " ")
    )


def values(r, k):
    x = r[k]
    if x is None:
        return []
    if (
        k == "reported_task"
        and r["field_level_provenance"].get(k, {}).get("status") == "conflicting"
    ):
        return []
    if k == "reported_task":
        return sorted(
            set(
                t.strip()
                for t in re.split("[,/+]", x)
                if t.strip() and t not in ["NA", "No"]
            )
        )
    if k == "sample_representation" and r["verification_status"] == "provisional":
        return []
    if k == "reuse":
        return x
    if x in [None, "NA", "N/A", "Unknown", ""] or (k in unknown and unknown[k] in x):
        return []
    return x if isinstance(x, list) else [x]


def table(header, rows):
    return (
        "| "
        + " | ".join(header)
        + " |\n|"
        + "---|" * len(header)
        + "\n"
        + "".join("| " + " | ".join(map(str, row)) + " |\n" for row in rows)
    )


def export(path, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def analyse(rows, edges):
    groups = {
        "temporal_trends/releases": ["release_year"],
        "representation_evolution/inputs": ["release_year", "representation"],
        "supervision_evolution/labels": ["release_year", "supervision"],
        "capability_evolution/objectives": ["release_year", "target_capabilities"],
        "supervision_evolution/granularity": ["release_year", "annotation_granularity"],
        "dataset_reuse/relations": ["reuse"],
        "dataset_reuse/origin": ["origin"],
        "representation_evolution/pairing": ["representation", "supervision"],
        "capability_evolution/pairing": ["supervision", "target_capabilities"],
        "research_gaps/specialties": ["medical_specialty", "target_capabilities"],
        "research_gaps/coverage": ["medical_specialty", "supervision"],
        "representation_evolution/samples": ["release_year", "sample_representation"],
    }
    for field in schema("release")["properties"]:
        if field.startswith("number_of_") or field == "duration_hours":
            groups["temporal_trends/" + field] = ["release_year", field]
    enriched = []
    for r in rows:
        reuse = [
            e["relationship_type"]
            for e in edges
            if e["source_release_id"] == r["release_id"]
        ]
        enriched.append(
            dict(r, reuse=reuse, origin="Derived" if r["parent_datasets"] else None)
        )
    summary = []
    for name, keys in groups.items():
        counts = Counter()
        known = 0
        for r in enriched:
            parts = [values(r, k) for k in keys]
            if all(parts):
                known += 1
                counts.update(product(*parts))
        export(
            "analysis/" + name + ".csv",
            [keys + ["release_count"]]
            + [list(k) + [n] for k, n in sorted(counts.items())],
        )
        summary.append([f"[{name}]({name}.csv)", known, len(rows) - known])
    write(
        "analysis/README.md",
        "# Historical analysis\n\nCoverage counts distinct candidate releases with all required fields. Cells count memberships. Scale tables show frequencies of individual reported measurements, never sums. Missing edges leave origin unknown.\n\n"
        + table(["Analysis", "Known", "Unknown"], summary)
        + "\n## Research gaps\n\nCompare specialty coverage with specialty–supervision coverage before interpreting sparse cells. Prioritize verification of units, dates and overlap. Apparent gaps may reflect missing annotation descriptions.\n",
    )


def figures(rows):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    matplotlib.rcParams.update(
        {"svg.hashsalt": "meddataevo", "font.family": "DejaVu Sans", "pdf.fonttype": 42}
    )
    out = Path("assets/figures")
    out.mkdir(exist_ok=True, parents=True)
    years = Counter(r["release_year"] for r in rows if r["release_year"])
    for tag, field, title in [
        ("timeline", None, "Candidate releases by inventory year"),
        ("inputs", "representation", "Reported input dimensions"),
        ("objectives", "target_capabilities", "Task indicators by inventory year"),
    ]:
        fig, ax = plt.subplots(figsize=(10, 3.7), layout="constrained")
        if not field:
            ax.bar(sorted(years), [years[y] for y in sorted(years)], color="#0072B2")
        else:
            codes = (
                ["A2", "A3", "A4"] if field == "representation" else ["C1", "C2", "C3"]
            )
            for c, col, marker in zip(
                codes, ["#0072B2", "#D55E00", "#008364"], ["o", "s", "^"]
            ):
                xs = sorted(years)
                ax.scatter(
                    xs,
                    [
                        sum(r["release_year"] == y and c in r[field] for r in rows)
                        for y in xs
                    ],
                    color=col,
                    marker=marker,
                    label=labels[c],
                    s=24,
                )
            ax.legend(frameon=False, loc="upper left", fontsize=9)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e1e6ed")
        ax.set_title(title, loc="left", weight="bold", pad=14)
        ax.set_ylabel("Candidate releases")
        n = sum(
            bool(r["release_year"]) and (not field or bool(values(r, field)))
            for r in rows
        )
        ax.set_xlabel(
            f"Inventory year   /   {n:,} eligible   ·   {len(rows)-n:,} unknown   ·   descriptive coverage only"
        )
        for fmt in ["svg", "pdf", "png"]:
            fig.savefig(
                out / (tag + "." + fmt),
                dpi=220,
                metadata=(
                    {"CreationDate": None, "ModDate": None}
                    if fmt == "pdf"
                    else {"Date": None} if fmt == "svg" else {}
                ),
            )
        plt.close(fig)


def publish(t, s):
    rows = t["release"]
    edges = t["relationship"]
    import curation as cur

    from dermatology import render

    skin_cards = render(t, table, show, export)
    from ophthalmology import render as render_eye

    from chest_xray import render as render_chest_xray
    from chest_ct import render as render_chest_ct
    from brain_mri import render as render_brain_mri
    from abdominal_ct import render as render_abdominal_ct
    from endoscopy import render as render_endoscopy
    from pathology import render as render_pathology

    chest_xray_cards = render_chest_xray(t, table, show, export)
    chest_ct_cards = render_chest_ct(t, table, show, export)
    brain_mri_cards = render_brain_mri(t, table, show, export)
    abdominal_ct_cards = render_abdominal_ct(t, table, show, export)
    endoscopy_cards = render_endoscopy(t, table, show, export)
    pathology_cards = render_pathology(t, table, show, export)
    eye_cards = render_eye(t, table, show, export)
    import phase2a

    research_cards = phase2a.build(t, export, table, s)
    pages = {}
    byid = {r["release_id"]: r for r in rows}
    sources = {x["upstream_record_id"]: x for x in t["evidence"]}
    claims = read("data/verified/claims.json")

    evidence = defaultdict(list)
    objectives = defaultdict(list)
    for c in claims:
        if c["verification_scope"] == "release":
            evidence[c["target_id"]].append(c)
    for tsk in t["task"]:
        objectives[tsk["release_id"]].append(tsk["objective"])

    def link(r, prefix=""):
        u = sources[r["upstream_record_id"][0]]["original_metadata"]
        url = r.get("homepage_url") or (u.get("url", "") if isinstance(u, dict) else "")
        target = (
            quote(url, safe=":/?=&%#+,;@~")
            if re.match("https?://", url)
            else r["upstream_url"]
        )
        return f"[{show(r['dataset_name'])}]({prefix}dataset-cards/{r['release_id']}.md) [↗]({target})"

    relation_rows = []
    mermaid = "graph LR\n"
    for e in edges:
        a, b = [byid[e[k + "_release_id"]] for k in ["source", "target"]]
        relation_rows.append(
            [
                link(a, "../"),
                e["relationship_type"],
                link(b, "../"),
                f"[{e['newly_added_information']}]({e['evidence_url']}) — {show(e['evidence_description'])}",
            ]
        )
        mermaid += f"  {a['release_id'].replace('-','')}[\"{a['dataset_name']}\"] -->|{e['relationship_type']}| {b['release_id'].replace('-','')}[\"{b['dataset_name']}\"]\n"
    write("assets/diagrams/lineage.mmd", mermaid)
    write(
        "lineage/README.md",
        "# Verified links\n\n```mermaid\n"
        + mermaid
        + "```\n\n"
        + table(["Source", "Relation", "Target", "Evidence"], relation_rows),
    )
    for r in rows:
        fields = "release_id dataset_family_id release_year version institution country medical_specialty reported_anatomy organ reported_condition clinical_procedure reported_modality reported_scale number_of_patients number_of_images number_of_volumes number_of_frames number_of_videos number_of_qa_pairs input_structure output_structure sample_representation annotation_type annotation_granularity reported_label reported_task original_tasks subsequent_tasks potential_applications newly_added_information access_type licence paper_url verification_status review_notes".split()
        card = (
            "# "
            + link(r, "../")
            + "\n\n[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)\n\n"
        )
        card += "Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.\n\n"
        card += table(
            ["Field", "Value", "Status"],
            [
                [
                    k.replace("_", " ").capitalize(),
                    show(r[k]),
                    r["field_level_provenance"].get(k, {}).get("status", "unknown"),
                ]
                for k in fields
            ],
        )
        card += "\n## Research axes\n\n"
        for k in axes:
            card += (
                "- "
                + ", ".join(labels[v] for v in r[k])
                + " ("
                + r["field_level_provenance"][k]["status"]
                + ")\n"
            )
        related = [
            line
            for line, e in zip(relation_rows, edges)
            if r["release_id"] in (e["source_release_id"], e["target_release_id"])
        ]
        card += "\n## Lineage\n\n" + (
            table(["Source", "Relation", "Target", "Evidence"], related)
            if related
            else "No verified edge recorded.\n"
        )
        card += "\n## Evidence\n\n"
        if r["release_id"] in evidence:
            card += f"Latest verified release field: {show(r['last_verified'])}\n\n"
        for claim in evidence.get(r["release_id"], []):
            card += f"[{show(claim['source_title'])}]({claim['source_url']}) — {show(claim['evidence_description'])}\n\n"
        for i in r["upstream_record_id"]:
            card += f"- [{i}]({sources[i]['upstream_url']})\n"
        pages["dataset-cards/" + r["release_id"] + ".md"] = (
            card
            + research_cards[r["release_id"]]
            + skin_cards.get(r["release_id"], "")
            + chest_xray_cards.get(r["release_id"], "")
            + chest_ct_cards.get(r["release_id"], "")
            + brain_mri_cards.get(r["release_id"], "")
            + abdominal_ct_cards.get(r["release_id"], "")
            + endoscopy_cards.get(r["release_id"], "")
            + pathology_cards.get(r["release_id"], "")
            + eye_cards.get(r["release_id"], "")
        )
    for dim, key in dims.items():
        bins = defaultdict(list)
        for r in rows:
            for val in (
                sorted(set(objectives[r["release_id"]]))
                if dim == "task"
                else values(r, key)
            ) or ["Unknown"]:
                bins[str(val)].append(r)
        body = (
            "# Browse by "
            + dim
            + "\n\n[Home](../../README.md) · ↗ opens the recorded source or the inventory row. Memberships can overlap.\n\n"
        )
        for val, group in sorted(bins.items()):
            body += "## " + show(labels.get(val, val)) + f" ({len(group)})\n\n"
            body += (
                table(
                    ["Dataset", "Year", "Task"],
                    [
                        [
                            link(r, "../../"),
                            show(r["release_year"]),
                            (
                                show(sorted(set(objectives[r["release_id"]])))
                                if dim == "task"
                                else show(r["reported_task"])
                            ),
                        ]
                        for r in group
                    ],
                )
                + "\n"
            )
        pages[f"browse/by-{dim}/README.md"] = body + "\n[Historical eligibility](../../docs/phase3a_audit.md) · [Coverage by stratum](../../data/exports/three_axis_coverage.csv)\n"
    cur.reconcile_pages(
        pages, "data/processed/generated.json", read("data/verified/redirects.json")
    )
    analyse(rows, edges)
    figures(rows)
    from evolution import build as build_evolution

    if Path("data/verified/evolution.json").exists():
        build_evolution(t, table)
    # Matplotlib writes spaces at line breaks inside SVG path data on Windows.
    for stem in (
        "inputs",
        "objectives",
        "timeline",
        "ophthalmology_scope",
        "chest_xray_scope",
        "chest_ct_scope",
        "brain_mri_scope",
        "abdominal_ct_scope",
        "endoscopy_scope",
        "pathology_scope",
    ):
        svg = Path("assets/figures", stem + ".svg")
        if svg.exists():
            write(
                svg,
                "\n".join(
                    line.rstrip()
                    for line in svg.read_text(encoding="utf8").splitlines()
                )
                + "\n",
            )
    keys = list(rows[0])
    export(
        "data/exports/releases.csv",
        [keys]
        + [
            [
                (
                    json.dumps(r[k], ensure_ascii=False)
                    if isinstance(r[k], (list, dict))
                    else r[k]
                )
                for k in keys
            ]
            for r in rows
        ],
    )
    write(
        "data/exports/releases.jsonl",
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
    )
    metrics = table(
        ["Indicator", "Count"], [[k.replace("_", " "), n] for k, n in s.items()]
    )
    write(
        "docs/migration.md",
        "# Migration audit\n\n"
        + metrics
        + "\n[Source matching](../data/review/reconciliation.json) · [Duplicate groups](../data/review/duplicates.json) · [Review queue](../data/review/queue.json)\n\nSee [definitions](methodology.md).\n",
    )
    write(
        "timeline/README.md",
        "# Inventory chronology\n\n![Counts](../assets/figures/timeline.svg)\n\n[Year tables](../browse/by-year/README.md)\n\n"
        + table(
            ["Inventory year", "Releases"],
            [
                [y, n]
                for y, n in sorted(
                    Counter(r["release_year"] or "Unknown" for r in rows).items(),
                    key=lambda x: str(x[0]),
                )
            ],
        ),
    )
    write(
        "docs/data_dictionary.md",
        "# Release dictionary\n\n"
        + table(
            ["Field", "JSON type", "Populated"],
            [
                [k, show(v["type"]), sum(r[k] is not None for r in rows)]
                for k, v in schema("release")["properties"].items()
            ],
        )
        + "\nSee [coverage](coverage.md), [verification rules](verification_workflow.md) and [identifier policy](identifier_policy.md). Join release.dataset_id to dataset and dataset.dataset_family_id to family.family_id. Join task.release_id and subsets.task_id for finer scopes. verified/claims.json contains dated source assertions. processed/assertions.json preserves active values and history at each scope. The release provenance baseline retains pre-correction values. A conflicting scalar is withheld, with an unknown code for an axis or the inventory title for display.\n",
    )
    cov = read("data/processed/coverage.json")
    write(
        "docs/coverage.md",
        "# Release field coverage\n\n[Phase 3A audit](phase3a_audit.md) · [Selection effects](analysis_selection_bias.md)\n\nCount and percentage of all candidate releases. [Phase 2A audit](phase2a_audit.md) · [Eligibility by analysis](analysis_readiness.md)\n\n"
        + table(
            ["Field", *next(iter(cov.values())).keys()],
            [
                [
                    k,
                    *[
                        str(x["count"]) + " (" + str(x["percent"]) + "%)"
                        for x in v.values()
                    ],
                ]
                for k, v in cov.items()
            ],
        ),
    )
    nav = " · ".join(f"[{d.title()}](browse/by-{d}/README.md)" for d in dims)
    case = lambda rid: link(byid[rid])
    for file in ["README", "PROJECT_STATUS"]:
        write(
            file + ".md",
            read_template(file).format(
                s=s,
                nav=nav,
                metrics=metrics,
                frames=case("r-63b8064da6b410a6"),
                vqa=case("r-7f47348d590ed2d1"),
                video=case("r-7852b0f4972c46f4"),
            ),
        )


def read_template(file):
    return Path("scripts", file + ".in").read_text("utf8")
