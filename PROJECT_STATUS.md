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
| task assertions | 1504 |
| subsets | 2 |
| verified edges | 15 |
| fully verified | 0 |
| partially verified | 134 |
| provisional matches | 1 |
| unresolved | 902 |
| manual review | 1124 |
| inferred labels | 2637 |
| releases with inference | 1106 |
| provisional families | 989 |
| release status counts | {'partial': 134, 'requires_manual_review': 801, 'unverified': 188, 'provisional': 1} |


## Ophthalmology evidence review

[Scope and open questions](docs/ophthalmology_verification_report.md) · [Evolution](docs/ophthalmology_evolution.md) · [Records](data/exports/ophthalmology_verified.jsonl) · [Corrections](data/exports/ophthalmology_corrections.csv) · [Lineage](data/exports/ophthalmology_lineage.jsonl)

## Phase 2

Run `python scripts/pipeline.py` and `python -m unittest discover -s tests -v` after installing requirements. Triage [unresolved records](data/review/queue.json) by identity, units and rights. Verify the PathologyVQA crosswalk, task boundaries, patient counts and study overlap before drawing clinical conclusions. Add independent catalogs through the [source registry](docs/adding_new_datasets.md). See the [dermatology review](docs/dermatology_verification_report.md) for field checks, unresolved identities and release-specific denominators.
