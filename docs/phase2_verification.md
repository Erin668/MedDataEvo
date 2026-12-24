# Phase 2 global evidence audit

[Global screening](../data/exports/global_screening_ledger.csv) · [Outside six](../data/exports/outside_six.csv) · [Backlog](../data/exports/verification_backlog.csv) · [Eligibility](../data/exports/analysis_readiness.csv) · [Evidence](../data/exports/phase2_screening.jsonl) · [Field additions](../data/exports/phase2_changes.csv) · [Measurement units](../data/exports/phase2_counts.csv)

The comparator is commit `5357194a4b095032871fb2d5885a54cb925aa85c`. Each release ID counts once. Category assignment for the comparison uses the first structured import. Multiple views remain visible in the ledger. The review phase uses the earliest applicable category in the requested order. All phases also undergo a final gap check. A specialty exclusion applies only within that specialty.

The six original reviews leave 300 releases outside their union. The abdominal CT and brain MRI reviews reduce this to 33. The earlier independent estimate was 302. The original ID list was unavailable, so category differences cannot establish which individual IDs changed.

| Primary category | Earlier audit | Current | Difference |
|---|---|---|---|
| 3D MR Datasets | 216 | 216 | 0 |
| 3D PET Datasets | 29 | 29 | 0 |
| 3D Ultrasound Datasets | 18 | 18 | 0 |
| Ultrasound | 13 | 12 | -1 |
| Others | 10 | 9 | -1 |
| MRI Datasets | 8 | 8 | 0 |
| 3D Other Datasets | 7 | 7 | 0 |
| PET | 1 | 1 | 0 |

## Outcomes and remaining work

| Review group | Releases | Added evidence | No direct fields | Analysis eligible |
|---|---|---|---|---|
| MRI | 252 | 135 | 31 | 37 |
| Ultrasound | 45 | 36 | 4 | 10 |
| PET | 73 | 65 | 7 | 25 |
| Other imaging | 48 | 18 | 8 | 13 |
| CT and X-ray | 342 | 169 | 61 | 97 |
| Cross-specialty | 383 | 25 | 76 | 44 |


490 new evidence assertions cover 448 releases. 1143 releases retain open checks. The backlog includes possible inapplicability, source mismatches and unverified rights. Missing information does not imply a negative finding. A retrieved page alone never supplies verified fields. Archive entries use the matched catalogue identifier and structured metadata tables. Version 1 dates identify archive deposits. Measurements may describe later snapshots or only a named download. Archive subjects include controls, phantoms and nonhuman material where specified. Never sum repeated collection views or convert file counts into patients.

## Before and after

| Metric | Before | After | Change |
|---|---|---|---|
| releases | 1143 | 1143 | 0 |
| screened | 1110 | 1143 | 33 |
| with_direct_evidence | 599 | 958 | 359 |
| direct_fields | 6334 | 9737 | 3403 |
| verified | 3 | 4 | 1 |
| partial | 594 | 952 | 358 |
| requires_manual_review | 456 | 139 | -317 |
| unverified | 90 | 48 | -42 |
| conflicting | 0 | 0 | 0 |
| dataset_name | 91 | 527 | 436 |
| release_year | 149 | 435 | 286 |
| paper_url | 174 | 196 | 22 |
| homepage_url | 229 | 544 | 315 |
| input_structure | 517 | 635 | 118 |
| output_structure | 447 | 547 | 100 |
| sample_representation | 45 | 149 | 104 |
| supervision | 61 | 167 | 106 |
| annotation_granularity | 406 | 504 | 98 |
| original_tasks | 470 | 587 | 117 |
| target_capabilities | 61 | 189 | 128 |
| newly_added_information | 58 | 69 | 11 |
| access_type | 164 | 358 | 194 |
| licence | 148 | 370 | 222 |
| construction | 110 | 147 | 37 |
| lineage | 108 | 124 | 16 |
| scale | 219 | 520 | 301 |
| representation_ready | 30 | 123 | 93 |
| supervision_ready | 23 | 102 | 79 |
| objective_ready | 20 | 109 | 89 |
| scale_ready | 23 | 146 | 123 |
| reuse_ready | 25 | 55 | 30 |
| evolution_analysis_ready | 38 | 226 | 188 |


Screened initially means membership in any of eight inventories. After review it means a documented global outcome. Direct fields count active evidence-backed release fields. Construction coverage includes documented acquisition, annotation method, source or transformation. Lineage coverage includes explicit parent or descendant fields and confirmed inventory links. The baseline scale count uses direct numeric fields. The after column also includes newly sourced measurements with explicit scopes. Indexed excerpts are distinguished in the claim verification method. The backlog includes even fully verified core records if expanded fields lack evidence. These coverage indicators do not relax [historical eligibility](analysis_readiness.md). The five analyses retain their previous gates. Inspect both endpoints before drawing historical conclusions. Dates of publications and challenges are distinct from deposit dates.
