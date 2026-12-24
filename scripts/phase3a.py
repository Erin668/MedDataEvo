"""Evidence-preserving historical analysis exports. No changes to eligibility rules."""

import json, re
from collections import Counter, defaultdict
from pathlib import Path
from pipeline import read, write
from phase2a import AXES, verified, documents, csv, DERIVED, DIRECT, OUT

CORE = AXES[:3]
UNKNOWN = "Unknown"


def values(r, g, k):
    v = r.get(k) if k in g else None
    return (v if isinstance(v, list) else [v]) if v else []


def blockers(r, a):
    g = verified(r)
    common = ["dataset_name", "release_year"]
    if r["verification_status"] == "conflicting":
        common += ["resolve conflict"]
    req = dict(
        representation=["input_structure", "output_structure"],
        supervision=["supervision"],
        objective=["original_tasks", "target_capabilities"],
        scale=[],
        reuse=[],
    )
    if a["sample_status"] not in ("direct", DERIVED):
        req["representation"].append("sample_representation or complete task bindings")
    if (
        a["sample_status"] in ("direct", DERIVED)
        and a["structure_verified"]
        and not a["representation_ready"]
        and not set(common) - g
    ):
        req["representation"].append("pending task binding")
    if not any(
        k.startswith("number_of_") and k != "number_of_annotators" and r[k] for k in g
    ):
        req["scale"].append("verified numeric scale with unit")
    if not a["lineage_verified"]:
        req["reuse"].append("verified relationship")
    result = {k: [v for v in common + req[k] if v not in g] for k in AXES}
    assert all(bool(result[k]) != a[k + "_ready"] for k in AXES), r["dataset_name"]
    return result


def chronology(r, g, meta, claims):
    dates = [d.copy() for d in meta.get("dates", [])]
    for k, label in [
        ("data_collection_period", "collection"),
        ("publication_year", "publication"),
        ("release_year", "documented release"),
    ]:
        if k not in g:
            continue
        eid = r["field_level_provenance"][k]["evidence_id"]
        c = claims[eid]
        s = c["evidence_description"]
        if (
            k == "publication_year"
            and "dataset_evolution_type" in g
            and r["dataset_evolution_type"]
            in (
                "derived_from",
                "reannotated_from",
                "subset_of",
                "extracted_from",
                "merged_from",
            )
        ):
            label = "derived release publication"
        if k == "release_year":
            if any(d["evidence_id"] == eid for d in dates):
                continue
            if "archive deposit" in s or "Kaggle record" in s or "Kaggle version" in s:
                label = "repository deposit"
            elif re.search(
                "training (data |dataset )?release|release of training", s, re.I
            ):
                label = "training availability"
            elif "challenge edition" in s.lower():
                label = "challenge edition"
        dates.append(dict(kind=label, year=r[k], evidence_id=eid, scope=s))
    for d in dates:
        c = claims[d["evidence_id"]]
        assert c["target_id"] == r["release_id"]
        d.update(source=c["source_url"], verified_at=c["verified_at"])
    primary = min(
        (
            d["year"]
            for d in dates
            if d["kind"]
            in (
                "training availability",
                "public repository release",
                "first public availability",
            )
        ),
        default=None,
    )
    return dict(
        first_documented_availability=primary,
        date_events=dates,
        date_uncertainty=(
            "Earliest supported for this scope"
            if primary
            else "First public availability unresolved"
        ),
    )


def observation(inp):
    for term, label in [
        ("frame", "frame"),
        ("video", "video"),
        ("study|exam", "study or examination"),
        ("volume|3d", "volume"),
        ("slice", "slice"),
        ("patch", "patch"),
        ("image|photograph|radiograph|mammogram|cephalogram", "image"),
        ("report", "report"),
    ]:
        if re.search(r"\b(" + term + r")s?\b", inp, re.I):
            return label
    return inp or UNKNOWN


def task_rows(r, g, views, tasks, meta, claims):
    rid = r["release_id"]
    direct = views["direct_sample"]
    entries = {x["task_id"]: x for x in views["task_samples"] if x.get("task_id")}
    known = [t for t in tasks if t["status"] == "original"]
    for t in known:
        tid = t["task_id"]
        obj = t["objective"]
        x = entries.get(tid, {})
        b = meta.get("bindings", {}).get(obj)
        inp = []
        out = []
        ev = []
        state = "unknown"
        method = x.get("reason") or "No unique binding"
        scope = x.get("scope")
        gran = UNKNOWN
        if b:
            inp = [b["input"]]
            out = [b["output"]]
            scope = b["scope"]
            state = "derived"
            method = "Reviewed projection onto one objective"
            ev = documents(
                r,
                {
                    "input_structure",
                    "output_structure",
                    "original_tasks",
                    "sample_representation",
                }
                & g,
            )
            assert {"input_structure", "output_structure", "original_tasks"} <= g
        elif x.get("verification_status") in (DIRECT, DERIVED):
            inp = x["input_components"]
            out = x["output_components"]
            ev = x["evidence_ids"]
            method = x["derivation_method"]
            state = "direct" if x["verification_status"] == DIRECT else "derived"
        elif (
            not x
            and direct
            and len(known) == 1
            and not t.get("subset_ids")
            and {
                "input_structure",
                "output_structure",
                "original_tasks",
                "sample_representation",
            }
            <= g
            and len(
                documents(
                    r,
                    {
                        "input_structure",
                        "output_structure",
                        "sample_representation",
                        "original_tasks",
                    },
                )
            )
            == 1
            and not re.search(
                r"\bor\b|subset|where available|depending|unlabel|\|",
                r["input_structure"] + " " + r["output_structure"],
                re.I,
            )
        ):
            inp = [r["input_structure"]]
            out = [r["output_structure"]]
            ev = documents(r, {"sample_representation"})
            method = "Single objective and sample in the same source assertion"
            state = "direct"
        elif (
            r["field_level_provenance"].get("sample_representation", {}).get("status")
            == "inferred"
        ):
            state = "inferred"
        if inp and out:
            if "annotation_granularity" in g and len(known) == 1:
                gran = r["annotation_granularity"]
                ev = ev + documents(r, {"annotation_granularity"})
            if b:
                gran = b.get("granularity", gran)
                ev = ev + documents(
                    r, {"annotation_granularity", "annotation_type"} & g
                )
            assert ev and all(claims[e]["target_id"] == rid for e in ev)
        else:
            inp = []
            out = []
            state = "inferred" if state == "inferred" else "unknown"
        unit = observation(" ".join(inp))
        yield dict(
            release_id=rid,
            dataset_name=r["dataset_name"],
            task_id=tid,
            objective=obj,
            objective_source=t["source"],
            subset_ids=t.get("subset_ids", []),
            scope=scope,
            observation_unit=unit,
            input_components=inp,
            output_components=out,
            supervision_components=out,
            contextual_information=[
                z
                for z in inp
                if re.search("metadata|clinical data|question|demographic", z, re.I)
            ],
            temporal_structure=x.get("temporal_structure")
            or (unit if unit in ["video", "frame"] else UNKNOWN),
            pairing_relationship="Task input and reference target" if inp else UNKNOWN,
            annotation_granularity=gran,
            evidence_ids=sorted(set(ev)),
            evidence_urls=sorted(
                set(x.get("evidence_urls", []) + [claims[e]["source_url"] for e in ev])
            ),
            derivation_method=method,
            representation_status=state,
        )


def summaries(rows):
    out = {k: sum(r[k + "_ready"] for r in rows) for k in AXES}
    out.update(
        all_three=sum(all(r[k + "_ready"] for k in CORE) for r in rows),
        any_analysis=sum(any(r[k + "_ready"] for k in AXES) for r in rows),
    )
    return out


def dimensions(r, g, a):
    year = r["release_year"] if "release_year" in g else None
    period = year - year % 5 if year else None
    return dict(
        year=[str(year or UNKNOWN)],
        period=[f"{period}–{period+4}" if period else UNKNOWN],
        specialty=values(r, g, "medical_specialty"),
        modality=values(r, g, "imaging_modality"),
        representation=values(r, g, "representation")
        or ([observation(r["input_structure"])] if "input_structure" in g else []),
        supervision=values(r, g, "supervision"),
        objective=values(r, g, "original_tasks"),
        origin=(
            ["Derived"]
            if values(r, g, "dataset_evolution_type")
            and r["dataset_evolution_type"]
            in (
                "derived_from",
                "reannotated_from",
                "subset_of",
                "merged_from",
                "extracted_from",
            )
            else [UNKNOWN]
        ),
    )


def build(t, ready, ledger, axes, cards, export, table):
    import csv as reader

    base = read("data/verified/phase3a_baseline.json")
    reviews = read("data/verified/phase3a_reviews.json")
    claims = {x["evidence_id"]: x for x in read("data/verified/claims.json")}
    old = read("data/verified/phase2_screening.json")
    tasks = defaultdict(list)
    for task in t["task"]:
        tasks[task["release_id"]].append(task)
    audit = []
    samples = []
    releases = []
    matrix = defaultdict(list)
    pending = []
    total_joint = summaries(ready)["all_three"]
    database = []
    byid = {x["release_id"]: x for x in ready}
    screen = {x["release_id"]: x for x in ledger}
    assert len(t["release"]) == len(axes) == len(ready) == len(ledger)
    for r, v in zip(t["release"], axes):
        rid = r["release_id"]
        l = screen[rid]
        a = byid[rid]
        g = verified(r)
        m = reviews.get(rid, {})
        assert rid == v["release_id"]
        ref = dict(release_id=rid, dataset_name=r["dataset_name"])
        flags = {k + "_ready": a[k + "_ready"] for k in AXES}
        mask = "".join(str(int(flags[k + "_ready"])) for k in CORE)
        gaps = blockers(r, a)
        missing = sorted(set().union(*(gaps[k] for k in CORE)))
        sources = sorted(
            set(
                old[rid]["inspected"]
                + l["review_sources"]
                + [claims[e]["source_url"] for e in m.get("claims", [])]
            )
        )
        result = "Targeted field review" if m.get("claims") else l["check_result"]
        insufficient = not sources and not g
        if m.get("source_check"):
            sources = sorted(set(sources + [m["source_check"]["source"]]))
            result = m["source_check"]["outcome"] + " " + result
        if not sources and result in [
            "rate_limited",
            "unreadable",
            "metadata_returned",
        ]:
            sources = sorted(
                {
                    o["original_metadata"]["url"]
                    for o in t["evidence"]
                    if o.get("release_id") == rid
                    and isinstance(o.get("original_metadata"), dict)
                    and o["original_metadata"].get("url")
                }
            )
        cat = (
            "A"
            if not missing
            else (
                "F"
                if insufficient
                else (
                    "E"
                    if "dataset_name" not in g
                    else "B" if len(missing) == 1 else "C" if len(missing) == 2 else "D"
                )
            )
        )
        d = chronology(r, g, m, claims)
        tr = list(task_rows(r, g, v, tasks[rid], m, claims))
        for row in tr:
            row["eligible_for_representation"] = bool(
                a["representation_ready"]
                and row["representation_status"] in ("direct", "derived")
            )
        samples.extend(tr)
        unresolved = [x["task_id"] for x in tr if not x["input_components"]]
        dims = dimensions(r, g, a)
        if m.get("origin"):
            assert claims[m["origin"]["evidence_id"]]["target_id"] == rid
            dims["origin"] = [m["origin"]["value"]]
        dims["availability_year"] = [str(d["first_documented_availability"] or UNKNOWN)]
        for dimension, labels in dims.items():
            for label in sorted(set(labels or [UNKNOWN])):
                matrix[dimension, label].append(flags)
        matrix["intersection", mask].append(flags)
        record = dict(
            **ref,
            category=cat,
            primary_gap_count=len(missing),
            core_pattern=mask,
            **flags,
            **{k + "_gaps": gaps[k] for k in AXES},
            unresolved_task_ids=unresolved,
            identity_unresolved="dataset_name" not in g,
            insufficient_evidence=insufficient,
            inapplicable_analyses=m.get("inapplicable", []),
        )
        audit.append(record)
        details = dict(
            **ref,
            **flags,
            all_three=mask == "111",
            release_year=r["release_year"] if "release_year" in g else None,
            **d,
            representation_status=a["sample_status"],
            sample=v["direct_sample"],
            supervision=values(r, g, "supervision"),
            original_objectives=values(r, g, "original_tasks"),
            subsequent_use=values(r, g, "subsequent_tasks"),
            potential_applications=values(r, g, "potential_applications"),
            capabilities=values(r, g, "target_capabilities"),
            annotation_source=values(r, g, "annotation_source"),
            annotation_method=values(r, g, "annotation_method"),
            supervision_origin=m.get("supervision_origin", {}),
            provenance_classification=m.get("origin", {}),
            annotation_type=values(r, g, "annotation_type"),
            lineage_ids=a["relationship_ids"],
            field_evidence=a["evidence_by_field"],
        )
        database.append(dict(**details, tasks=tr, dimensions=dims))
        if any(flags.values()):
            releases.append(details)
        l.update(
            core_pattern=mask,
            phase3a_category=cat,
            phase3a_evidence=m.get("claims", []),
            phase3a_source_check=m.get("source_check", {}),
            primary_gaps=missing,
        )
        cards[rid] += (
            "\n## Historical evidence\n\n[Gap audit](../docs/phase3a_audit.md) · "
            + cat
            + " · Core eligibility "
            + mask
            + ". First documented availability: "
            + str(d["first_documented_availability"] or "unresolved")
            + ".\n\n"
            + (
                "Open core requirements: " + ", ".join(missing) + ".\n"
                if missing
                else "All three primary criteria met.\n"
            )
        )
        for x in tr:
            cards[rid] += (
                "\n- "
                + x["objective"]
                + " ("
                + x["representation_status"]
                + "): "
                + (
                    " → ".join(
                        [
                            " + ".join(x["input_components"]),
                            " + ".join(x["output_components"]),
                        ]
                    )
                    if x["input_components"]
                    else x["derivation_method"]
                )
                + "\n"
            )
        more = sorted(set(l["open_fields"]) - set(missing))
        if (
            missing
            or more
            or unresolved
            or not all(flags.values())
            or not d["first_documented_availability"]
            or l["outcome"] != "fully verified"
        ):
            blocked = [k for k in AXES if gaps[k]]
            why = (
                "No source supports a release-level field. " + l["review"]
                if insufficient
                else (
                    "Alias or edition unresolved"
                    if cat == "E"
                    else (
                        "Missing direct evidence or an unambiguous task binding"
                        if missing or unresolved
                        else "Additional historical or verification fields remain open"
                    )
                )
            )
            check = (
                "Match accession and edition to author documentation"
                if "dataset_name" in missing
                else (
                    "Locate first public training manifest or dated release notice"
                    if "release_year" in missing
                    or not missing
                    and not d["first_documented_availability"]
                    else "Check annotation protocol and task-specific split for "
                    + ", ".join(
                        missing or unresolved or more or blocked or ["final review"]
                    )
                )
            )
            pending.append(
                dict(
                    **record,
                    other_open_fields=more,
                    investigated_sources=sources,
                    search_outcome=result,
                    reason=why,
                    prior_review=l["review"],
                    source_check=m.get("source_check", {}),
                    first_availability_unresolved=not bool(
                        d["first_documented_availability"]
                    ),
                    next_investigation=check,
                    affected_analyses=blocked,
                    period=dims["period"][0],
                    specialty=dims["specialty"] or [UNKNOWN],
                    dataset_type=dims["modality"] or [UNKNOWN],
                )
            )

    # Interleave strata within a fixed gap budget, without preferring modern releases.
    strata = Counter()
    for row in sorted(pending, key=lambda x: x["release_id"]):
        key = (
            row["primary_gap_count"],
            row["period"],
            tuple(row["specialty"]),
            tuple(row["dataset_type"]),
        )
        row["stratum_round"] = strata[key] + 1
        strata[key] += 1
    pending.sort(
        key=lambda x: (
            x["primary_gap_count"] or 100,
            x["stratum_round"],
            x["release_id"],
        )
    )
    for i, row in enumerate(pending, 1):
        row["priority"] = i
    lookup = {r["release_id"]: r for r in pending}
    with open(OUT + "verification_backlog.csv", encoding="utf8", newline="") as f:
        backlog = list(reader.DictReader(f))
    for row in backlog:
        v = lookup.get(row["release_id"], {})
        row.update(
            phase3a_priority=v.get("priority"),
            phase3a_next=v.get("next_investigation"),
            phase3a_status=v.get("search_outcome"),
        )
    csv(export, "verification_backlog", backlog)
    for i in range(8):
        matrix["intersection", format(i, "03b")]
    cov = []
    for (dimension, label), group in sorted(matrix.items()):
        counts = summaries(group)
        cov.append(
            dict(
                dimension=dimension,
                stratum=label,
                inventory=len(group),
                **counts,
                inventory_share=round(len(group) / len(ready), 6),
                eligible_share=round(counts["all_three"] / max(1, total_joint), 6),
            )
        )
    for name, data in [
        ("phase3a_gap_audit", audit),
        ("phase3a_verification_queue", pending),
        ("remaining_evidence_gaps", sorted(pending, key=lambda x: x["release_id"])),
        ("evolution_ready_releases", releases),
        (
            "evolution_ready_tasks",
            [x for x in samples if x["eligible_for_representation"]],
        ),
        ("phase3a_task_audit", samples),
        ("three_axis_coverage", cov),
    ]:
        csv(export, name, data)
    write("data/processed/evolution_metadata.json", database)
    before = summaries(
        [
            {k + "_ready": flag == "1" for k, flag in zip(AXES, bits)}
            for bits in base["flags"].values()
        ]
    )
    after = summaries(ready)
    stats = dict(
        before=before,
        after=after,
        category=Counter(x["category"] for x in audit),
        intersection=Counter(x["core_pattern"] for x in audit),
        tasks=Counter(x["representation_status"] for x in samples),
        eligible_tasks=sum(x["eligible_for_representation"] for x in samples),
        joint_dated=sum(
            x["all_three"] and bool(x["first_documented_availability"])
            for x in database
        ),
        queue=len(pending),
        reviewed=len(reviews),
        claims=sum(len(x["claims"]) for x in reviews.values()),
        availability=sum(bool(x["first_documented_availability"]) for x in database),
        statuses=Counter(r["verification_status"] for r in t["release"]),
    )
    write("analysis/phase3a/statistics.json", stats)
    report(base, stats, cov, table, ready)
    path = Path("docs/analysis_readiness.md")
    write(
        path,
        path.read_text(encoding="utf8")
        + f"\n[Phase 3A audit](phase3a_audit.md) · {after['all_three']} releases satisfy all three primary criteria. [Per-analysis exclusions](../data/exports/phase3a_gap_audit.csv)\n",
    )


def report(base, s, cov, table, ready):
    b = s["before"]
    a = s["after"]
    nav = "[Methods](evolution_metadata_methodology.md) · [Selection bias](analysis_selection_bias.md) · [Gap audit](../data/exports/phase3a_gap_audit.csv) · [Verification queue](../data/exports/phase3a_verification_queue.csv) · [Outstanding evidence](../data/exports/remaining_evidence_gaps.csv)"
    write(
        "docs/phase3a_audit.md",
        f"""# Evolution-oriented metadata audit

{nav}

The recalculated comparator is `{base['commit']}`. It contains {len(base['flags'])} candidate releases, {base['screened']} screenings by unique ID, {base['relationships']} verified inventory relationships and {base['cases']} case studies. The current inventory comprises {len(ready)} releases. {s['claims']} new field assertions accompany a combined review of dates, task bindings, source access and evidence across {s['reviewed']} targeted release records. All records were evaluated under the existing gates.

{table(['Analysis','Baseline','Current','Difference'],[[k,b[k],a[k],a[k]-b[k]] for k in b])}
{table(['Verification state','Baseline','Current'],[[k,n,s['statuses'].get(k,0)] for k,n in base['statuses'].items()])}
{table(['Gap category','Releases'],[[x,s['category'].get(x,0)] for x in 'ABCDEFG'])}
The [eligible release table](../data/exports/evolution_ready_releases.csv) includes any eligible analysis. The [task table](../data/exports/evolution_ready_tasks.csv) contains {s['eligible_tasks']} resolved representations on eligible releases. The [complete original task audit](../data/exports/phase3a_task_audit.csv) retains unresolved objectives. {s['availability']} releases have explicitly distinguished availability events. Only {s['joint_dated']} jointly eligible releases also have separately supported availability dates. A verified release year alone does not establish first public access.

For example, the [MIMIC-CXR version record](https://physionet.org/content/mimic-cxr/2.0.0/) separates the clinical observation period from version publication. The [TotalSegmentator MRI archive](https://zenodo.org/records/22688334) describes version 3. Its update date and annotation inventory cannot be backdated to the first version.

### Research implications

The [LiTS calendar](https://competitions.codalab.org/competitions/17094) places the initial training batch before the 2017 event. The [CT-ORG archive](https://www.cancerimagingarchive.net/collection/ct-org/) distinguishes the common organ labels from optional brain annotations. The [BraTS 2018 protocol](https://www.med.upenn.edu/cbica/brats2018/data.html) restricts survival information to a subset. These differences affect temporal attribution, observability and target availability. Eligible records remain subject to task-specific restrictions.

There are {s['queue']} resumable reviews, including secondary gaps on otherwise eligible records. Some pages are unavailable, describe a different edition or establish an archive collection without establishing its learning sample. Evidence is preserved in the [assertion register](../data/verified/claims.json) and [structured database](../data/processed/evolution_metadata.json).
""",
    )
    write(
        "docs/evolution_metadata_methodology.md",
        """# Historical metadata methodology

[Audit](phase3a_audit.md) · [Eligibility](analysis_readiness.md) · [Field evidence](../data/verified/claims.json)

The unit is a release identifier. Task rows are projections and must not be added to estimate clinical volume. The three primary dimensions describe observable input, supervision and intended capability. The existing five gates are unchanged. Direct evidence for a release description does not establish every task pairing. The task audit includes original objectives only. Subsequent uses and proposed applications are separate fields. No implied reasoning, causal effect or exhaustive annotation coverage follows from a task name.

Direct samples reproduce documented schemas. Derived rows require the existing common-assertion checks or an explicit [reviewed task projection](../data/verified/phase3a_reviews.json). Single-objective descriptions require matching evidence. A composite component preserves its documented wording. Context is recorded only when explicit. Unit labels summarise the input wording. Inferred and unknown bindings cannot enter the eligible task export. Empty values indicate missing evidence. Generated or automatically extracted labels, manual expert annotation and clinical observations are recorded only where supported by the protocol. Taxonomy codes describe supported components without implying that all components have been coded.

The date ledger separates collection, publication, release, repository deposit, challenge edition and training access. Major updates and derived benchmark publications require explicit event evidence. A publication attached to a documented derivative is tagged separately and does not by itself establish a benchmark launch. For a primary time series, use first_documented_availability and report exclusions. Training access may require registration. Organizer calendars may record a schedule. Default eligibility and coverage tables retain the verified release year for comparability. The availability_year stratum uses only separately supported access events. Publication of a versioned record establishes a date for that distribution, not unrestricted access to its files. No publication or acquisition year is substituted. A dated repository version need not be the first public version of its family.

A denotes all three primary gates. B, C and D denote one, two and at least three outstanding requirements, counting shared fields once. F takes precedence when no direct release field or supporting source was accessible. Attempted URLs may still be recorded. E denotes other identity gaps. G is reserved for explicit non-applicability, which cannot be established by missing evidence. Analysis-specific flags remain independent. The queue prioritises the smallest positive core gap budget, interleaves period, specialty and modality strata within this budget and breaks ties by stable ID. Secondary reviews follow. Resume by examining the named source, adding dated scoped claims and rebuilding. The search outcome can refer to a prior inspection. Automated reassessment does not constitute a new source visit.
""",
    )
    rows = [x for x in cov if x["dimension"] == "intersection"]
    group = [x for x in cov if x["dimension"] in ("period", "origin")]
    contrasts = sorted(
        [
            x
            for x in cov
            if x["dimension"]
            in (
                "specialty",
                "modality",
                "period",
                "supervision",
                "objective",
                "representation",
            )
            and x["inventory"] >= 10
        ],
        key=lambda x: -abs(x["eligible_share"] - x["inventory_share"]),
    )[:10]
    write(
        "docs/analysis_selection_bias.md",
        f"""# Selection effects in historical analysis

[All strata](../data/exports/three_axis_coverage.csv) · [Audit](phase3a_audit.md)

Of {len(ready)} candidate releases, {a['all_three']} ({100*a['all_three']/len(ready):.1f}%) meet all three criteria. Bits indicate representation, supervision and objective eligibility in that order.

{table(['Pattern','Releases'],[[x['stratum'],x['inventory']] for x in rows])}
{table(['Period or origin','Inventory','All three','Any analysis'],[[x['stratum'],x['inventory'],x['all_three'],x['any_analysis']] for x in group])}

## Largest differences in composition

Strata with at least ten inventory records are ranked by absolute difference in share. The denominators are the entire inventory and the joint eligible cohort respectively.

{table(['Dimension','Stratum','Inventory share','Eligible share','Difference (pp)'],[[x['dimension'],str(x['stratum']).replace('|','/'),f"{100*x['inventory_share']:.1f}%",f"{100*x['eligible_share']:.1f}%",f"{100*(x['eligible_share']-x['inventory_share']):+.1f}"] for x in contrasts])}

Dated challenges and curated archives offer more opportunities to establish identity and supervision than undocumented mirrors. Targeting near-complete records can amplify this difference. Unknown years are mechanically excluded by the temporal gate. These are descriptive contrasts within a selected catalogue, not estimates of adoption in medicine. Labels can overlap. Five-year bins start at multiples of five. Representation strata use verified codes or descriptive input units. Absence of a documented parent cannot establish an original collection. Origin remains unknown unless affirmative provenance is available. Neither a missing field nor a zero eligible count implies clinical absence.
""",
    )
