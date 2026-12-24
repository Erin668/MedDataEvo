"""Evidence-scoped analysis views. Never write derived facts into release claims."""

import json, re
from collections import Counter, defaultdict
from pathlib import Path
from pipeline import read, write
from curation import core

DIRECT = "verified_present"
DERIVED = "derived_from_verified_fields"
IO = {"input_structure", "output_structure"}
SIX = "dermatology ophthalmology endoscopy pathology chest_xray chest_ct".split()
AXES = "representation supervision objective scale reuse".split()
OUT = "data/exports/"


def verified(r):
    return {k for k, p in r["field_level_provenance"].items() if p["status"] == DIRECT}


def documents(r, fields):
    return sorted(
        {
            r["field_level_provenance"][k]["evidence_id"]
            for k in fields
            if r["field_level_provenance"].get(k, {}).get("evidence_id")
        }
    )


def samples(r, tasks, views):
    good = verified(r)
    rid = r["release_id"]
    if not IO <= good or "sample_representation" in good:
        return []
    p = r["field_level_provenance"]
    inp, out = r["input_structure"], r["output_structure"]
    result = []
    keys = IO | {"original_tasks"}
    shared = set.intersection(
        *[
            {
                v.get("evidence_id")
                for v in p.get(k, {}).get("history", [])
                if v["status"] == DIRECT and v.get("value") == r[k]
            }
            for k in keys
        ]
    )
    multiple = len(tasks) > 1
    for t in tasks or [{}]:
        tid = t.get("task_id")
        evidence = documents(r, keys & good)
        reason = ""
        scoped = views.get(tid, [])
        ann = out
        scope = None
        if p.get("sample_representation", {}).get("status") == "conflicting":
            reason = "Conflicting sample evidence"
        elif (
            not tid
            or not keys <= good
            or not shared
            or len(tasks) != len(set(r["original_tasks"]))
        ):
            reason = "No common active claim for task and structures"
        elif re.search(
            r"\bor\b|/|depending|subset|track-specific|task-specific|and/or", inp, re.I
        ) or re.search(
            r"subset|where available|depending|when available|some cases", out, re.I
        ):
            reason = "Alternative inputs or conditional labels"
        elif len(scoped) > 1 or t.get("subset_ids"):
            reason = "Multiple or separately scoped bindings"
        elif scoped:
            view = scoped[0]
            scope = view.get("scope")
            if (
                view["objective"] != t["objective"]
                or view.get("source_url") != p["input_structure"]["source"]
            ):
                reason = "Different scope or evidence source"
            elif multiple:
                ann = view.get("annotation") or ""
                parts = [a.strip().casefold() for a in re.split(r"[,;/]", out)]
                if (
                    not ann
                    or ann.casefold() not in parts
                    or len(parts) < 2
                    or not all(len(views.get(z["task_id"], [])) == 1 for z in tasks)
                ):
                    reason = "Task output is not isolated in the verified claim"
                elif any(
                    z["task_id"] != tid
                    and views[z["task_id"]][0].get("annotation") == ann
                    and views[z["task_id"]][0].get("scope") == scope
                    for z in tasks
                ):
                    reason = "Tasks share an unspecialized output"
        elif multiple:
            reason = "No explicit task binding"
        if not reason and re.search(
            r"images and videos|mixed|multiple projection", inp, re.I
        ):
            reason = "Mixed acquisition or input scope"
        if (
            not reason
            and re.search(r"frames?|clips?", str(scope), re.I)
            and "video" in inp.lower()
        ):
            reason = "Temporal sampling unit requires confirmation"
        if not reason and r["dataset_name"] in {
            "Chest ImaGenome v1.0.0",
            "CXR-LT",
            "Eye Gaze Data for Chest X-rays",
            "REFLACX v1.0.0",
        }:
            reason = "Task-specific inputs or reading context require review"
        if (
            not reason
            and re.search(
                r"generation|prediction of future|caption|retrieval|question answering",
                t["objective"],
                re.I,
            )
            and multiple
        ):
            reason = "Input direction needs task review"
        if not reason and re.search(
            r"unlabel|unlabelled|unlabeled|partial labels", str(scope), re.I
        ):
            reason = "Incomplete labels"
        if not reason and r["dataset_name"] in {
            "FLARE22",
            "FLARE23",
            "NODE21",
            "ImageCLEF 2016",
            "ImageCLEF 2016 (Duplicate)",
        }:
            reason = "Mixed supervision or distinct task inputs"
        parts_in = [inp]
        if inp == "Frontal radiograph with question":
            parts_in = ["Frontal radiograph", "Question"]
        result.append(
            dict(
                release_id=rid,
                task_id=tid,
                objective=t.get("objective"),
                scope=scope,
                input_components=[] if reason else parts_in,
                output_components=[] if reason else [ann],
                supervision_components=[] if reason else [ann],
                temporal_structure=(
                    "unspecified"
                    if reason
                    or not re.search("video|sequence|temporal|longitudinal", inp, re.I)
                    else inp
                ),
                pairing_type=(
                    "unresolved" if reason else "task input and annotated target"
                ),
                human_readable_representation=(
                    "" if reason else " + ".join(parts_in + [ann])
                ),
                evidence_ids=sorted(set(evidence) | shared),
                derivation_method=(
                    "manual review required"
                    if reason
                    else (
                        "common release claim and explicit task annotation"
                        if multiple
                        else "single task in common release claim"
                    )
                ),
                verification_status="manual_review" if reason else DERIVED,
                reason=reason,
            )
        )
    return result


def indicators(r, paired, linked):
    g = verified(r)
    v = dict(
        identity_verified="dataset_name" in g,
        structure_verified=IO <= g,
        supervision_verified="supervision" in g,
        task_verified="original_tasks" in g,
        temporal_verified="release_year" in g,
        access_verified={"licence", "access_type"} <= g,
        lineage_verified=linked,
    )
    ok = (
        v["identity_verified"]
        and v["temporal_verified"]
        and r["verification_status"] != "conflicting"
    )
    v.update(
        representation_ready=ok
        and v["structure_verified"]
        and (paired or "sample_representation" in g),
        supervision_ready=ok and v["supervision_verified"],
        objective_ready=ok and v["task_verified"] and "target_capabilities" in g,
        scale_ready=ok
        and any(
            k.startswith("number_of_") and k != "number_of_annotators" and r[k]
            for k in g
        ),
        reuse_ready=ok and linked,
    )
    v["evolution_analysis_ready"] = any(v[a + "_ready"] for a in AXES)
    return v


def csv(export, name, rows):
    def cell(v):
        return (
            json.dumps(v, ensure_ascii=False, sort_keys=True)
            if isinstance(v, (list, dict))
            else v
        )

    export(
        OUT + name + ".csv",
        [list(rows[0])] + [[cell(v) for v in row.values()] for row in rows],
    )


def mapping(axis, value):
    value = value.casefold()
    rules = {
        "representation": {
            "A2": [
                "fundus photography image",
                "histology image",
                "microscopy image",
                "whole-slide image",
                "chest radiograph",
            ],
            "A3": ["abdomen ct volume", "liver ct volume", "kidney ct volume"],
            "A4": ["videos", "video", "ophthalmic surgical video sequence"],
        },
        "supervision": {
            "B2": ["class labels", "class label", "image label", "image grades"],
            "B3": ["bounding boxes"],
            "B4": [
                "pixel masks",
                "instance masks",
                "polyp masks",
                "instrument masks",
                "lesion masks",
                "binary lesion mask",
                "region masks",
            ],
            "B5": ["point coordinates"],
            "B9": ["caption"],
        },
        "target_capabilities": {
            "C1": [
                "classification",
                "phase recognition",
                "attribute recognition",
                "disease classification",
                "multi-label classification",
                "nucleus classification",
                "subfigure classification",
            ],
            "C2": [
                "nodule detection",
                "polyp detection",
                "disc and fovea localization",
            ],
            "C3": [
                "segmentation",
                "lesion segmentation",
                "vessel segmentation",
                "polyp segmentation",
                "nucleus segmentation",
                "instrument segmentation",
                "semantic segmentation",
                "tumour segmentation",
            ],
            "C4": ["image registration"],
            "C10": ["visual question answering"],
        },
    }
    return next((c for c, labels in rules[axis].items() if value in labels), None)


def build(t, export, table, inventory):
    rows = t["release"]
    if not Path("data/verified/phase2a_baseline.json").exists() and not any(
        Path("data/verified", a + ".json").exists() for a in SIX
    ):
        return {r["release_id"]: "" for r in rows}
    baseline = read("data/verified/phase2a_baseline.json")
    bindings = read("data/verified/phase2a_bindings.json")
    legacy_tasks = defaultdict(list)
    for track in read("data/verified/dermatology.json")["tasks"]:
        legacy_tasks[track["release_id"]].append(track)
    screens = defaultdict(dict)
    views = defaultdict(list)
    tasks = defaultdict(list)
    edges = defaultdict(list)
    originals = defaultdict(set)
    for item in t["evidence"]:
        meta = item["original_metadata"]
        if isinstance(meta, dict) and meta.get("name"):
            originals[item["release_id"]].add(meta["name"])
    claims = {c["evidence_id"]: c for c in read("data/verified/claims.json")}
    for e in t["relationship"]:
        if e["verification_status"] == "verified":
            for k in ("source_release_id", "target_release_id"):
                edges[e[k]].append(e["relationship_id"])
    for task in t["task"]:
        if task["status"] == "original":
            tasks[task["release_id"]].append(task)
    for name in SIX + ["abdominal_ct", "brain_mri"]:
        for x in map(
            json.loads, Path(OUT + name + "_verified.jsonl").read_bytes().splitlines()
        ):
            rid = x["release_id"]
            state = x.get("status", x.get("review_status"))
            screens[rid][name] = state
            for v in x.get("task_records", []):
                if v.get("task_id") and v not in views[v["task_id"]]:
                    views[v["task_id"]].append(v)
    for x in read("data/verified/dermatology.json")["excluded"]:
        screens[x["release_id"]].setdefault("dermatology", "excluded")
    cards = {}
    ledger = []
    audit = []
    ready = []
    gaps = []
    axes = []
    before = 0
    for r in rows:
        rid = r["release_id"]
        g = verified(r)
        p = r["field_level_provenance"]
        record = dict(release_id=rid, dataset_name=r["dataset_name"])
        checks = samples(r, tasks[rid], views)
        if rid in bindings:
            for task in tasks[rid]:
                binding = bindings[rid].get(task["objective"])
                if binding:
                    assert binding["evidence_ids"] == documents(
                        r, {"sample_representation"}
                    )
                    assert (
                        binding["human_readable_representation"]
                        in r["sample_representation"]
                    )
                checks.append(
                    dict(
                        release_id=rid,
                        task_id=task["task_id"],
                        objective=task["objective"],
                        scope=None,
                        input_components=[],
                        output_components=[],
                        supervision_components=(
                            binding["output_components"] if binding else []
                        ),
                        temporal_structure="unspecified",
                        pairing_type=binding["scope"] if binding else "unresolved",
                        human_readable_representation="",
                        evidence_ids=documents(r, {"sample_representation"}),
                        derivation_method=(
                            "documented sample schema"
                            if binding
                            else "manual review required"
                        ),
                        verification_status=DIRECT if binding else "manual_review",
                        reason=(
                            ""
                            if binding
                            else "Study linkage does not establish the separate task input"
                        ),
                    )
                )
                if binding:
                    checks[-1].update(binding)
        audit.extend(checks)
        derived = [x for x in checks if x["verification_status"] == DERIVED]
        complete = bool(derived) and len(derived) == len(checks)
        v = indicators(r, complete, bool(edges[rid]))
        if rid in bindings and any(x["reason"] for x in checks):
            v["representation_ready"] = False
            v["evolution_analysis_ready"] = any(v[a + "_ready"] for a in AXES)
        before += int(
            rid in baseline["identities"]
            and indicators(r, False, bool(edges[rid]))["evolution_analysis_ready"]
        )
        status = (
            "direct"
            if "sample_representation" in g
            else (
                "mixed"
                if derived and not complete
                else (
                    DERIVED
                    if complete
                    else "manual_review" if checks else "insufficient evidence"
                )
            )
        )
        scope = screens[rid]
        ledger.append(
            dict(
                **record,
                original_names=sorted(originals[rid]),
                identity_evidence=documents(r, {"dataset_name"} & g),
                identity_review=(
                    "explicit name evidence"
                    if v["identity_verified"]
                    else (
                        "verify alias and edition against homepage"
                        if "homepage_url" in g
                        else (
                            "review source identity"
                            if r["verification_status"] == "partial"
                            else "no direct name evidence"
                        )
                    )
                ),
                review_sources=sorted(
                    {claims[i]["source_url"] for i in documents(r, g) if i in claims}
                ),
                screened=bool(scope),
                screened_in_six=any(s in SIX for s in scope),
                **{s: scope.get(s, "not_screened") for s in SIX + ["abdominal_ct", "brain_mri"]},
                global_status=r["verification_status"],
                unresolved_identity=not v["identity_verified"],
                evidence_unavailable=not any(p[k].get("evidence_id") for k in g),
                analysis_ready=v["evolution_analysis_ready"],
            )
        )
        ready.append(
            dict(
                **record,
                **v,
                sample_status=status,
                relationship_ids=edges[rid],
                evidence_by_field={
                    k: p[k]["evidence_id"] for k in sorted(g) if p[k].get("evidence_id")
                },
            )
        )
        for k in sorted(core - g):
            gaps.append(
                dict(
                    **record,
                    field=k,
                    status=p.get(k, {}).get("status", "unknown"),
                    evidence=p.get(k, {}).get("history", []),
                    derived_available=bool(derived) and k == "sample_representation",
                )
            )
        axis = {}
        for k, source in [
            ("representation", "input_structure"),
            ("supervision", "annotation_type"),
            ("target_capabilities", "original_tasks"),
        ]:

            axis[k] = dict(
                status=p.get(k, {}).get("status", "unknown"),
                value=r[k],
                evidence_ids=documents(r, {k} & g),
                supporting_field=source,
                supporting_value=r[source] if source in g else None,
                supporting_ids=documents(r, {source} & g),
            )
        tracks = []
        for track in legacy_tasks[rid]:
            assert track["task_id"] in {task["task_id"] for task in tasks[rid]}
            tracks.append(
                dict(
                    release_id=rid,
                    task_id=track["task_id"],
                    objective=track["objective"],
                    scope=track["image_pool"],
                    input_components=track["input_structure"].split(" + "),
                    output_components=[track["output_structure"]],
                    supervision_components=[track["output_structure"]],
                    temporal_structure="unspecified",
                    pairing_type="challenge track",
                    human_readable_representation=track["input_structure"]
                    + " + "
                    + track["output_structure"],
                    evidence_ids=documents(r, {"sample_representation"} & g),
                    evidence_urls=track["evidence_urls"],
                    derivation_method="existing challenge task ledger",
                    verification_status=DIRECT,
                )
            )
        axes.append(
            dict(
                **record,
                axes=axis,
                direct_sample=(
                    r["sample_representation"] if "sample_representation" in g else None
                ),
                direct_sample_evidence=documents(r, {"sample_representation"} & g),
                task_samples=checks or tracks,
            )
        )
        eligible = [a for a in AXES if v[a + "_ready"]]
        card = (
            "\n## Analysis readiness\n\n[Criteria](../docs/analysis_readiness.md) · Sample evidence: "
            + status
            + ". Eligible analyses: "
            + (", ".join(eligible) or "none")
            + ".\n\n"
        )
        if v["identity_verified"]:
            card += (
                "Identity evidence: ["
                + r["dataset_name"]
                + "]("
                + p["dataset_name"]["source"]
                + ")."
                + chr(10) * 2
            )
        for x in checks:
            card += (
                "- "
                + (x["objective"] or "Task unresolved")
                + " · "
                + (x["human_readable_representation"] or x["reason"])
                + " · "
                + str(x["scope"] or "release task")
                + " · "
                + ", ".join(x["evidence_ids"])
                + "\n"
            )
        cards[rid] = card.rstrip() + "\n"
    csv(
        export,
        "axis_mappings",
        [
            dict(
                release_id=r["release_id"],
                axis=k,
                code=code,
                source_field=source,
                source_value=value,
                evidence_ids=documents(r, {source}),
                status=DERIVED,
            )
            for r in rows
            for k, source in [
                ("representation", "input_structure"),
                ("supervision", "annotation_type"),
                ("target_capabilities", "original_tasks"),
            ]
            if source in verified(r)
            and k not in verified(r)
            and r["field_level_provenance"].get(k, {}).get("status") != "conflicting"
            for value in (r[source] if isinstance(r[source], list) else [r[source]])
            for code in [mapping(k, value)]
            if code
        ],
    )
    import phase2

    phase2.build(t, ledger, ready, cards, export, table)
    for n, data in [
        ("global_screening_ledger", ledger),
        ("analysis_readiness", ready),
        ("sample_representation_audit", audit),
        ("unresolved_core_fields", gaps),
    ]:
        csv(export, n, data)
    write(
        OUT + "research_axes.jsonl",
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in axes),
    )
    report(rows, baseline, before, ready, audit, ledger, t, table, inventory)
    import phase3a
    phase3a.build(t, ready, ledger, axes, cards, export, table)
    csv(export, "global_screening_ledger", ledger)
    return cards


def report(rows, b, before, ready, audit, ledger, t, table, inventory):
    import matplotlib.pyplot as plt

    d = {x["release_id"] for x in audit if x["verification_status"] == DERIVED}
    direct = {x["release_id"] for x in audit if x["verification_status"] == DIRECT}
    pending = {x["release_id"] for x in audit if x["reason"]}
    counts = Counter(k for r in rows for k in verified(r))
    metrics = [[k, b["fields"][k], counts[k]] for k in sorted(b["fields"])]
    total = sum(x["evolution_analysis_ready"] for x in ready)
    strict = sum(r["verification_status"] == "verified" for r in rows)
    metrics.append(
        ["Outstanding review issues", b["outstanding_issues"], inventory["unresolved"]]
    )
    metrics.extend(
        [
            ["Derived sample releases", 0, len(d)],
            ["Fully verified", b["verified"], strict],
            ["Analysis ready", before, total],
            [
                "Verified families",
                b["verified_families"],
                sum(x["verification_status"] == "verified" for x in t["family"]),
            ],
            [
                "Unresolved identity",
                b["releases"] - len(b["identities"]),
                len(rows) - counts["dataset_name"],
            ],
            [
                "Missing direct core fields",
                b["missing_core"],
                sum(not core <= verified(r) for r in rows),
            ],
            [
                "Below strict verification",
                b["releases"] - b["verified"],
                len(rows) - strict,
            ],
        ]
    )
    n = {k: sum(x[k + "_ready"] for x in ready) for k in AXES}
    outcome = dict(
        eligible=len(d | direct | pending),
        direct=len(direct),
        direct_with_pending=len(direct & pending),
        complete=len(d - pending),
        mixed=len(d & pending),
        manual_only=len(pending - d - direct),
        derived_tasks=sum(x["verification_status"] == DERIVED for x in audit),
    )
    six = [x for x in ledger if x["screened_in_six"]]
    stats = dict(
        comparison=metrics,
        samples=outcome,
        analyses=n,
        six_unique=len(six),
        six_screenings=sum(x[k] != "not_screened" for x in six for k in SIX),
        screened=sum(x.get("screened_in_eight", x["screened"]) for x in ledger),
    )
    write("analysis/phase2a/statistics.json", stats)
    names = [
        [
            r["dataset_name"],
            r["verification_status"],
            r["review_notes"].split("; Check identity")[0],
        ]
        for r in rows
        if core <= verified(r)
    ]
    details = table(["Catalogue alias", "Strict status", "Review notes"], names)
    chart = defaultdict(Counter)
    links = []
    for r, v in zip(rows, ready):
        for a in AXES:
            if v[a + "_ready"]:
                chart[r["release_year"]][a] += 1
                links.append(
                    [
                        a,
                        r["release_year"],
                        f"[{r['dataset_name']}](../../dataset-cards/{r['release_id']}.md)",
                    ]
                )
    write(
        "browse/by-readiness/README.md",
        "# Eligible releases by analysis\n\n[Criteria](../../docs/analysis_readiness.md)\n\n"
        + table(["Analysis", "Release year", "Record"], sorted(links)),
    )
    fig, ax = plt.subplots(figsize=(10, 4), layout="constrained")
    years = list(range(min(chart), max(chart) + 1)) if chart else []
    for i, a in enumerate(AXES):
        ax.bar(
            [y + 0.16 * (i - 2) for y in years],
            [chart[y][a] for y in years],
            width=0.15,
            label=a.title(),
        )
    ax.set_title("Eligible releases by documented release year")
    ax.set_ylabel("Releases per analysis")
    ax.legend(ncol=3, fontsize=8)
    for ext in ["svg", "pdf", "png"]:
        fig.savefig(
            "assets/figures/analysis_readiness." + ext,
            metadata=(
                {"Date": None}
                if ext == "svg"
                else {"CreationDate": None} if ext == "pdf" else {}
            ),
        )
    plt.close(fig)
    write(
        "docs/phase2a_audit.md",
        f"""# Phase 2A evidence audit

The local baseline includes the abdominal CT review on top of ffab7b2. It contains {b['releases']} releases, {b['families']} families, {b['partial']} partially verified releases and {b['eligible']} eligible structure pairs. Baseline readiness applies the new criteria retrospectively using the original identity set. Direct field counts exclude derived samples.

{table(['Indicator','Before','After'],metrics)}

## Sample audit

Of {outcome['eligible']} eligible releases, {outcome['direct']} gained directly documented samples ({outcome['direct_with_pending']} with an additional unresolved task), {outcome['complete']} have complete derived task coverage, {outcome['mixed']} have both derived and unresolved tasks and {outcome['manual_only']} require review throughout. The {outcome['derived_tasks']} derived task rows carry no additional observations.

## Direct core coverage

{details}

## Screening

The strict rule requires ten directly verified fields and no open review issues. Releases with direct core coverage and open issues remain partial. Outstanding review issues count the pipeline queue before the standard review reminder.

The six requested inventories contain {stats['six_screenings']} screenings across {len(six)} unique release IDs. Including the abdominal CT and brain MRI columns yields {stats['screened']} screened releases. A local exclusion has no global veto. A component establishes only its stated scope. Evidence unavailable means no active release field claim. Unresolved identity means no verified name. A strict decision still depends on outstanding review issues after all core fields are established.

KiTS and FLARE have explicit series membership from [KiTS organizers](https://kits-challenge.org/kits23/) and [FLARE organizers](https://github.com/JunMa11/FLARE). Family assignments are independent of [relationships](../data/processed/relationship.json). The [evolution graph](evolution/README.md) separately records reannotation, benchmark construction and shared observations. Overlap cannot establish family identity.

[Readiness](analysis_readiness.md) · [Sample rules](sample_representation_guidelines.md) · [Screening ledger](../data/exports/global_screening_ledger.csv) · [Core gaps](../data/exports/unresolved_core_fields.csv) · [Three axes](../data/exports/research_axes.jsonl)
""",
    )
    write(
        "docs/analysis_readiness.md",
        f"""# Analysis inclusion rules

Every analysis requires an explicitly verified resource name and release year and excludes conflicted releases. Identity refers to a documented resource or edition under its catalogue alias. The exact file revision may be unknown. Structure requires both input and output. Supervision and task indicators require direct supervision codes and original objectives respectively. Temporal verification uses release year. Access requires both licence and access type. Lineage requires participation in a verified relationship, including symmetric overlap.

{table(['Analysis','Additional condition','Eligible'],[[k,v,n[k]] for k,v in zip(AXES,['Verified structure and a direct sample or complete derived task coverage, with no pending task in this audit','Direct supervision code','Verified original tasks and direct capability codes','At least one direct patient, study, image, volume, video, frame or QA count','At least one verified incident inventory edge'])])}

Evolution readiness means eligibility for at least one analysis. The union contains {total} releases. Access is independent. For scale comparisons select a common unit and avoid summing reused cohorts. For reuse studies verify the counterpart before comparing dates. These counts describe documentation coverage.

![Historical eligibility](../assets/figures/analysis_readiness.svg)

[Browse eligible releases](../browse/by-readiness/README.md) · [Evidence and flags](../data/exports/analysis_readiness.csv)
""",
    )
    write(
        "docs/sample_representation_guidelines.md",
        """# Sample representation rules

[Task audit](../data/exports/sample_representation_audit.csv) · [Structured samples](../data/exports/research_axes.jsonl)

The audit tracks the original eligible cohort. Earlier direct samples are retained in the structured export, including the original ISIC track IDs and image pools. Direct release descriptions without a task mapping remain at release level. Use only active direct values for the same release and common evidence assertion. Keep task identifiers and subset qualifiers. Multiple objectives require an explicit output binding from the same source and a matching verified output component. Never combine labels across tasks. Alternatives, uncertain direction, mixed label availability and unresolved mappings require review. A single component can preserve a composite description verbatim. Temporal detail is unspecified unless the input explicitly describes time. Pairing describes the learning sample and makes no assertion about one-to-one cardinality.

The status derived_from_verified_fields identifies a deterministic view. It never contributes to strict verification. The three axis fields retain their original provenance. [Exact term mappings](../data/exports/axis_mappings.csv) list supported taxonomy codes separately for each verified phrase. This partial mapping does not exhaust a release’s labels or establish sample pairing. It never upgrades inferred codes or readiness. Supporting input, annotation and objective descriptions remain readable alongside inferred taxonomy codes. Missing and conflicting fields remain visible in the gap register. Task rows are not additive sample counts.
""",
    )
