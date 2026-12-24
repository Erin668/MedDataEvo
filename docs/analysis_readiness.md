# Analysis inclusion rules

Every analysis requires an explicitly verified resource name and release year and excludes conflicted releases. Identity refers to a documented resource or edition under its catalogue alias. The exact file revision may be unknown. Structure requires both input and output. Supervision and task indicators require direct supervision codes and original objectives respectively. Temporal verification uses release year. Access requires both licence and access type. Lineage requires participation in a verified relationship, including symmetric overlap.

| Analysis | Additional condition | Eligible |
|---|---|---|
| representation | Verified structure and a direct sample or complete derived task coverage, with no pending task in this audit | 123 |
| supervision | Direct supervision code | 102 |
| objective | Verified original tasks and direct capability codes | 109 |
| scale | At least one direct patient, study, image, volume, video, frame or QA count | 146 |
| reuse | At least one verified incident inventory edge | 55 |


Evolution readiness means eligibility for at least one analysis. The union contains 226 releases. Access is independent. For scale comparisons select a common unit and avoid summing reused cohorts. For reuse studies verify the counterpart before comparing dates. These counts describe documentation coverage.

![Historical eligibility](../assets/figures/analysis_readiness.svg)

[Browse eligible releases](../browse/by-readiness/README.md) · [Evidence and flags](../data/exports/analysis_readiness.csv)

[Phase 3A audit](phase3a_audit.md) · 92 releases satisfy all three primary criteria. [Per-analysis exclusions](../data/exports/phase3a_gap_audit.csv)
