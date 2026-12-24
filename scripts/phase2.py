"""Release-level screening and reproducible evidence-gap accounting."""

from collections import Counter
from pathlib import Path
from pipeline import read, write
from phase2a import verified, AXES, csv

FOLDER = "data/verified/"
ORDER = ["MRI", "Ultrasound", "PET", "Other imaging", "CT and X-ray", "Cross-specialty"]
FIELDS = "dataset_name release_year paper_url homepage_url input_structure output_structure sample_representation supervision annotation_granularity original_tasks target_capabilities newly_added_information access_type licence".split()
EXTRA = ["construction", "lineage", "scale"]


def stage(section):
    s = section.lower()
    for i, token in enumerate(
        ("mr", "ultrasound", "pet", "other", "ct dataset", "x-ray")
    ):
        if token in s:
            return ORDER[min(i, 4)]
    return ORDER[-1]


def coverage(r, a, review):
    g = verified(r)
    f = g.intersection(FIELDS)
    if g.intersection(
        {
            "original_data_source",
            "annotation_method",
            "acquisition_method",
            "dataset_evolution_type",
        }
    ) or review.get("construction"):
        f.add("construction")
    if a["lineage_verified"] or g.intersection({"parent_datasets", "derived_datasets"}):
        f.add("lineage")
    if any(
        k.startswith("number_of_") and k != "number_of_annotators" for k in g
    ) or review.get("counts"):
        f.add("scale")
    return f


def metrics(rows, ready, reviews, screened):
    m = Counter(releases=len(rows), screened=screened)
    for r in rows:
        rid = r["release_id"]
        a = ready[rid]
        m.update(sorted(coverage(r, a, reviews.get(rid, {}))))
        m[r["verification_status"]] += 1
        m["direct_fields"] += len(verified(r))
        m["with_direct_evidence"] += int(bool(verified(r)))
        for k in AXES + ["evolution_analysis"]:
            m[k + "_ready"] += int(a[k + "_ready"])
    return dict(m)


def build(t, ledger, ready, cards, export, table):
    if not Path(FOLDER + "phase2_screening.json").exists():
        return
    reviews = read(FOLDER + "phase2_screening.json")
    prior = read(FOLDER + "phase2_before.json")
    rows = {r["release_id"]: r for r in t["release"]}
    byid = {a["release_id"]: a for a in ready}
    assert (
        len(rows)
        == len(ledger)
        == len(byid)
        == len(set(l["release_id"] for l in ledger))
    )
    assert set(rows) == set(reviews) == set(byid)
    claims = {v["evidence_id"]: v for v in read(FOLDER + "claims.json")}
    sources = {x["upstream_record_id"]: x for x in t["evidence"]}
    queue = []
    delta = []
    counts = []
    audit = []
    gap = []
    for l in ledger:
        rid = l["release_id"]
        r = rows[rid]
        a = byid[rid]
        rev = reviews[rid]
        original = [
            sources[k]
            for k in r["upstream_record_id"]
            if isinstance(sources[k]["original_metadata"], dict)
        ]
        sections = list(
            dict.fromkeys(v["original_metadata"]["section"].strip() for v in original)
        )
        phase = min((stage(s) for s in sections), key=ORDER.index)
        ids = rev["claim_ids"]
        assert all(claims[k]["target_id"] == rid for k in ids)
        missing = [k for k in FIELDS + EXTRA if k not in coverage(r, a, rev)]
        eligibility = {k: a[k + "_ready"] for k in AXES}
        outcome = (
            "fully verified"
            if r["verification_status"] == "verified"
            else (
                "conflict"
                if r["verification_status"] == "conflicting"
                else (
                    "field evidence"
                    if verified(r)
                    else (
                        "component only"
                        if "component_only" in l.values()
                        else "unresolved"
                    )
                )
            )
        )
        ref = dict(release_id=rid, dataset_name=r["dataset_name"], phase=phase)
        eight = l["screened"]
        if not l["screened_in_six"]:
            gap.append(
                dict(
                    **ref,
                    primary_category=sections[0],
                    all_categories=sections,
                    screened_in_eight=eight,
                )
            )
        l.update(
            screened=True,
            screened_in_eight=eight,
            phase=phase,
            categories=sections,
            source_ids=[o["upstream_record_id"] for o in original],
            outcome=outcome,
            screened_on=rev["screened_on"],
            review=rev["review"],
            check_result=rev["check_result"],
            phase_claims=ids,
            open_fields=missing,
            **{k + "_ready": v for k, v in eligibility.items()},
        )
        if missing or outcome != "fully verified":
            queue.append(
                dict(
                    **ref,
                    outcome=outcome,
                    open_fields=missing,
                    review=rev["review"],
                    check_result=rev["check_result"],
                    source_urls=sorted(
                        set(
                            rev["inspected"]
                            + l["review_sources"]
                            + [o["original_metadata"].get("url", "") for o in original]
                        )
                        - {""}
                    ),
                    next_check=(
                        missing[0] if missing else "strict core and quality checks"
                    ),
                    blocked_analyses=[k for k, v in eligibility.items() if not v],
                )
            )
        for item in rev.get("counts", []):
            counts.append(dict(**ref, **item))
        for cid in ids:
            c = claims[cid]
            for k, v in c["verified_fields"].items():
                delta.append(
                    dict(
                        **ref,
                        field=k,
                        value=v,
                        evidence_id=cid,
                        source=c["source_url"],
                        verified_at=c["verified_at"],
                    )
                )
        audit.append(
            dict(
                **ref,
                **rev,
                outcome=outcome,
                eligibility=eligibility,
                open_fields=missing,
                field_evidence=a["evidence_by_field"],
                relationships=a["relationship_ids"],
            )
        )
        cards[rid] += (
            "\n## Global screening\n\n"
            + phase
            + " · "
            + outcome
            + ". "
            + rev["review"]
            + " [Methods](../docs/phase2_verification.md)\n"
        )
        for v in rev.get("counts", []):
            cards[
                rid
            ] += f"\n- [{v['scope']}]({v['source']}) — {v['count']:,} {v['unit']}\n"

    def ordered(records):
        return sorted(records, key=lambda v: (ORDER.index(v["phase"]), v["release_id"]))

    for n, records in [
        ("verification_backlog", queue),
        ("phase2_counts", counts),
        ("phase2_changes", delta),
        ("outside_six", gap),
    ]:
        csv(export, n, ordered(records))
    import json

    write(
        "data/exports/phase2_screening.jsonl",
        "".join(json.dumps(v, ensure_ascii=False) + "\n" for v in ordered(audit)),
    )
    current = metrics(rows.values(), byid, reviews, len(ledger))
    out = dict(
        before=prior["metrics"],
        after=current,
        backlog=len(queue),
        outside_six=len(gap),
        outside_eight=sum(not v["screened_in_eight"] for v in gap),
        categories=Counter(v["primary_category"] for v in gap),
        outcomes=Counter(l["outcome"] for l in ledger),
        new_assertions=sum(len(v["claim_ids"]) for v in audit),
        enriched=sum(bool(v["claim_ids"]) for v in audit),
        scoped_counts=len(counts),
    )
    write("analysis/phase2/statistics.json", out)
    md = f"""# Phase 2 global evidence audit

[Global screening](../data/exports/global_screening_ledger.csv) · [Outside six](../data/exports/outside_six.csv) · [Backlog](../data/exports/verification_backlog.csv) · [Eligibility](../data/exports/analysis_readiness.csv) · [Evidence](../data/exports/phase2_screening.jsonl) · [Field additions](../data/exports/phase2_changes.csv) · [Measurement units](../data/exports/phase2_counts.csv)

The comparator is commit `{prior['commit']}`. Each release ID counts once. Category assignment for the comparison uses the first structured import. Multiple views remain visible in the ledger. The review phase uses the earliest applicable category in the requested order. All phases also undergo a final gap check. A specialty exclusion applies only within that specialty.

The six original reviews leave {len(gap)} releases outside their union. The abdominal CT and brain MRI reviews reduce this to {out['outside_eight']}. The earlier independent estimate was 302. The original ID list was unavailable, so category differences cannot establish which individual IDs changed.

{table(['Primary category','Earlier audit','Current','Difference'],[[s,n,out['categories'][s],out['categories'][s]-n] for s,n in zip(['3D MR Datasets','3D PET Datasets','3D Ultrasound Datasets','Ultrasound','Others','MRI Datasets','3D Other Datasets','PET'],[216,29,18,13,10,8,7,1])])}
## Outcomes and remaining work

{table(['Review group','Releases','Added evidence','No direct fields','Analysis eligible'],[[phase,len(v),sum(bool(x['phase_claims']) for x in v),sum(x['evidence_unavailable'] for x in v),sum(x['analysis_ready'] for x in v)] for phase in ORDER for v in [[x for x in ledger if x['phase']==phase]]])}

{out['new_assertions']} new evidence assertions cover {out['enriched']} releases. {len(queue)} releases retain open checks. The backlog includes possible inapplicability, source mismatches and unverified rights. Missing information does not imply a negative finding. A retrieved page alone never supplies verified fields. Archive entries use the matched catalogue identifier and structured metadata tables. Version 1 dates identify archive deposits. Measurements may describe later snapshots or only a named download. Archive subjects include controls, phantoms and nonhuman material where specified. Never sum repeated collection views or convert file counts into patients.

## Before and after

{table(['Metric','Before','After','Change'],[[k,prior['metrics'].get(k,0),current.get(k,0),current.get(k,0)-prior['metrics'].get(k,0)] for k in dict.fromkeys(['releases','screened','with_direct_evidence','direct_fields','verified','partial','requires_manual_review','unverified','conflicting']+FIELDS+EXTRA+[k+'_ready' for k in AXES+['evolution_analysis']])])}

Screened initially means membership in any of eight inventories. After review it means a documented global outcome. Direct fields count active evidence-backed release fields. Construction coverage includes documented acquisition, annotation method, source or transformation. Lineage coverage includes explicit parent or descendant fields and confirmed inventory links. The baseline scale count uses direct numeric fields. The after column also includes newly sourced measurements with explicit scopes. Indexed excerpts are distinguished in the claim verification method. The backlog includes even fully verified core records if expanded fields lack evidence. These coverage indicators do not relax [historical eligibility](analysis_readiness.md). The five analyses retain their previous gates. Inspect both endpoints before drawing historical conclusions. Dates of publications and challenges are distinct from deposit dates.
"""
    write("docs/phase2_verification.md", md)
