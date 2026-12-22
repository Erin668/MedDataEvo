# Specialty reviews and engineering status

The existing inventory now supports scoped evidence, independent family membership, source registration, page ownership checks and per-field coverage. Review the [quality report](QUALITY_REPORT.md) and [verification workflow](docs/verification_workflow.md).

| Indicator | Count |
|---|---|
| readme rows | 1152 |
| json rows | 1152 |
| imported source occurrences | 2304 |
| combined occurrences | 2304 |
| conflicting assertions | 0 |
| original releases | 1124 |
| independent releases | 0 |
| independent datasets | 0 |
| datasets | 994 |
| verified families | 1 |
| conflicting releases | 0 |
| repeated names | 106 |
| paired | 1152 |
| malformed rows | 1 |
| missing links | 3 |
| reconciliation disagreements | 0 |
| exact duplicate groups | 19 |
| confirmed redundant rows | 28 |
| candidate groups | 249 |
| candidate releases | 378 |
| conflicting identity groups | 108 |
| documented corrections | 1 |
| families | 990 |
| releases | 1124 |
| task assertions | 1614 |
| subsets | 2 |
| verified edges | 19 |
| fully verified | 0 |
| partially verified | 237 |
| provisional matches | 0 |
| unresolved | 900 |
| manual review | 1124 |
| inferred labels | 2637 |
| releases with inference | 1106 |
| provisional families | 989 |
| release status counts | {'partial': 237, 'requires_manual_review': 726, 'unverified': 161} |


## Pathology evidence review

[Scope and source tables](docs/pathology_verification_report.md) · [Evolution](docs/pathology_evolution.md) · [Records](data/exports/pathology_verified.jsonl) · [Corrections](data/exports/pathology_corrections.csv) · [Lineage](data/exports/pathology_lineage.jsonl)

## Ophthalmology evidence review

[Scope and open questions](docs/ophthalmology_verification_report.md) · [Evolution](docs/ophthalmology_evolution.md) · [Records](data/exports/ophthalmology_verified.jsonl) · [Corrections](data/exports/ophthalmology_corrections.csv) · [Lineage](data/exports/ophthalmology_lineage.jsonl)

## Phase 2

Run `python scripts/pipeline.py` and `python -m unittest discover -s tests -v` after installing requirements. Triage [unresolved records](data/review/queue.json) by identity, units and rights. Verify task boundaries, patient counts and study overlap before drawing clinical conclusions. Add independent catalogs through the [source registry](docs/adding_new_datasets.md). See the [dermatology review](docs/dermatology_verification_report.md) for field checks, unresolved identities and release-specific denominators.
