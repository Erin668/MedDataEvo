# Project status

The pinned import, reconciliation, schema checks, multi-label mapping, evidence graph, cards, browsing pages, exports and descriptive analyses are implemented.

| Indicator | Count |
|---|---|
| readme rows | 1152 |
| json rows | 1152 |
| imported source occurrences | 2304 |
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
| families | 994 |
| releases | 1124 |
| task assertions | 1281 |
| subsets | 2 |
| verified edges | 4 |
| fully verified | 0 |
| partially verified | 8 |
| provisional matches | 1 |
| unresolved | 891 |
| manual review | 1124 |
| inferred labels | 2696 |
| releases with inference | 1120 |


## Resume

Install requirements and run `python scripts/pipeline.py` then `python -m unittest discover -s tests`. Review [flagged rows](data/review/queue.json) against original documentation, update [claims](data/verified/claims.json), and rebuild. Prioritize identity conflicts and ambiguous units. Confirm the pathology challenge crosswalk. Investigate ISIC task-specific overlap, Decathlon source cohorts, cataract workflow variants and external VQA source collections. MIMIC and MIMIC-CXR have no explicit named inventory rows. Additional sources require a separately pinned expansion. Full release curation and independent cohort counts remain open.
