# Specialty reviews and engineering status

[Phase 3A audit](docs/phase3a_audit.md) · [Historical coverage](data/exports/three_axis_coverage.csv) · [Research queue](data/exports/phase3a_verification_queue.csv)

[Global review](docs/phase2_verification.md) · [Screening ledger](data/exports/global_screening_ledger.csv) · [Verification backlog](data/exports/verification_backlog.csv)

[Phase 2A audit](docs/phase2a_audit.md) · [Analysis readiness](docs/analysis_readiness.md) · [Eligible releases](browse/by-readiness/README.md)

The existing inventory now supports scoped evidence, independent family membership, source registration, page ownership checks and per-field coverage. Review the [quality report](QUALITY_REPORT.md) and [verification workflow](docs/verification_workflow.md).

| Indicator | Count |
|---|---|
| readme rows | 1152 |
| json rows | 1152 |
| imported source occurrences | 2304 |
| combined occurrences | 2323 |
| conflicting assertions | 0 |
| original releases | 1124 |
| independent releases | 19 |
| independent datasets | 19 |
| datasets | 1013 |
| verified families | 3 |
| conflicting releases | 0 |
| repeated names | 106 |
| paired | 1152 |
| malformed rows | 1 |
| missing links | 3 |
| reconciliation disagreements | 0 |
| exact duplicate groups | 19 |
| confirmed redundant rows | 28 |
| candidate groups | 250 |
| candidate releases | 382 |
| conflicting identity groups | 108 |
| documented corrections | 1 |
| families | 1005 |
| releases | 1143 |
| task assertions | 2146 |
| subsets | 2 |
| verified edges | 112 |
| fully verified | 4 |
| partially verified | 952 |
| provisional matches | 0 |
| unresolved | 838 |
| manual review | 1139 |
| inferred labels | 2433 |
| releases with inference | 1087 |
| provisional families | 1002 |
| release status counts | {'partial': 952, 'requires_manual_review': 139, 'unverified': 48, 'verified': 4} |


The [Dataset Evolution Graph](docs/evolution/README.md) tracks documented reuse and uncertain overlaps independently of canonical release verification.

## Brain MRI evidence review

[Verification](docs/brain_mri_verification_report.md) · [Evolution](docs/brain_mri_evolution.md) · [Graph](docs/evolution/brain.md) · [Records](data/exports/brain_mri_verified.jsonl) · [Corrections](data/exports/brain_mri_corrections.csv) · [Lineage](data/exports/brain_mri_lineage.jsonl)

## Abdominal CT evidence review

[Verification](docs/abdominal_ct_verification_report.md) · [Evolution](docs/abdominal_ct_evolution.md) · [Graph](docs/evolution/abdomen.md) · [Records](data/exports/abdominal_ct_verified.jsonl) · [Corrections](data/exports/abdominal_ct_corrections.csv) · [Lineage](data/exports/abdominal_ct_lineage.jsonl)

## Chest CT evidence review

[Verification](docs/chest_ct_verification_report.md) · [Evolution](docs/chest_ct_evolution.md) · [Graph](docs/evolution/ct.md) · [Records](data/exports/chest_ct_verified.jsonl) · [Corrections](data/exports/chest_ct_corrections.csv) · [Lineage](data/exports/chest_ct_lineage.jsonl)

## Chest radiography evidence review

[Verification](docs/chest_xray_verification_report.md) · [Evolution](docs/chest_xray_evolution.md) · [Graph](docs/evolution/chest.md) · [Records](data/exports/chest_xray_verified.jsonl) · [Corrections](data/exports/chest_xray_corrections.csv) · [Lineage](data/exports/chest_xray_lineage.jsonl)

## Endoscopy evidence review

[Scope and source tables](docs/endoscopy_verification_report.md) · [Evolution](docs/endoscopy_evolution.md) · [Records](data/exports/endoscopy_verified.jsonl) · [Corrections](data/exports/endoscopy_corrections.csv) · [Lineage](data/exports/endoscopy_lineage.jsonl)

## Pathology evidence review

[Scope and source tables](docs/pathology_verification_report.md) · [Evolution](docs/pathology_evolution.md) · [Records](data/exports/pathology_verified.jsonl) · [Corrections](data/exports/pathology_corrections.csv) · [Lineage](data/exports/pathology_lineage.jsonl)

## Ophthalmology evidence review

[Scope and open questions](docs/ophthalmology_verification_report.md) · [Evolution](docs/ophthalmology_evolution.md) · [Records](data/exports/ophthalmology_verified.jsonl) · [Corrections](data/exports/ophthalmology_corrections.csv) · [Lineage](data/exports/ophthalmology_lineage.jsonl)

## Phase 2

Run `python scripts/pipeline.py` and `python -m unittest discover -s tests -v` after installing requirements. Triage [unresolved records](data/review/queue.json) by identity, units and rights. Verify task boundaries, patient counts and study overlap before drawing clinical conclusions. Add independent catalogs through the [source registry](docs/adding_new_datasets.md). See the [dermatology review](docs/dermatology_verification_report.md) for field checks, unresolved identities and release-specific denominators.
