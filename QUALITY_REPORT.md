# Dermatology review qualification

The [current audit](docs/dermatology_verification_report.md) and [statistics](analysis/dermatology/statistics.json) describe the evidence pass following Phase 1.5. The local build and 28 tests passed. Checks include all original Dermoscopy rows, field provenance, correction traceability, species and subset boundaries, ISIC task IDs and denominators, manifest intersections, internal navigation and deterministic offline regeneration. No clinical media were acquired. The original source files are unchanged. Partial verification does not imply a complete metadata record.

The historical audit below describes the earlier engineering baseline.

# Phase 1.5 · Before-and-after audit

Baseline [9484905](https://github.com/Erin668/MedDataEvo/commit/94849053c3c50e5755fee139703939fc1b99b5a3) was compared with the local Phase 1.5 build on Windows using Python 3.9. The [baseline](docs/phase1_baseline.json) preserves counts and sorted identifier fingerprints. This report records the qualification run. See [current statistics](data/processed/statistics.json) for later builds.

| Measure | Phase 1 | Phase 1.5 |
|---|---:|---:|
| README rows / JSON objects | 1,152 / 1,152 | 1,152 / 1,152 |
| Source occurrences / matched pairs | 2,304 / 1,152 | 2,304 / 1,152 |
| Redundant rows | 28 | 28 |
| Dataset IDs / candidate releases | 994 / 1,124 | 994 / 1,124 |
| Families | 994 provisional | 989 provisional + 1 verified |
| Task assertions / subsets | 1,281 / 2 | 1,281 / 2 |
| Verified lineage edges | 4 | 4 |
| Partially / fully verified releases | 8 / 0 | 8 / 0 |
| Independently registered releases | 0 | 0 |
| Automated tests passed | 11 | 22 |

## Preservation and identity

All source occurrences and pair mappings were identical to the baseline. Dataset, release, task, subset and relationship ID sets were preserved. All nine legacy claims retained their source URLs, descriptions and field values. The 81 previously verified field values and all release verification dates were preserved. The provisional pathology match retains its missing verification date. Two legacy subset associations now identify their original task explicitly. The parallel reported task token remains a distinct assertion.

Five former singleton keys map to one supported challenge series in the [family crosswalk](data/processed/family_crosswalk.json). The [ISIC archive](https://challenge.isic-archive.com/data/) supports this limited series check. No other family consolidation was attempted. The 106 repeated normalized titles and 108 provisional identities with multiple signatures remain distinct review signals.

## Acceptance checks

All 22 local tests passed, including content-preserving offline regeneration, internal Markdown navigation, schema checks, reference integrity, matching, history and generated page ownership. The disposable clean build registered two synthetic releases under one independent dataset. A patient count affected exactly one of seven ImageCLEF 2016 candidates. The fixture filled a missing year, added a field and a lineage edge, and associated two subsets with one of two tasks. Synthetic data never entered the production registry. Manual documents survived stale-page cleanup. A changed managed page blocked overwrite.

## Remaining uncertainty

[Coverage](docs/coverage.md) includes all 87 release fields. No release meets the full review threshold. There are 891 flagged candidates and 1,124 queue entries, including routine checks. The active evidence ledger has no unresolved contradictory claims. The malformed upstream row still has conflicting cells. No large-scale external validation, live link audit or remote CI execution was performed. Determinism was tested in one environment. Figure bytes can differ across platforms.

Use the [workflow](docs/verification_workflow.md) to begin Phase 2. The [source registry](docs/adding_new_datasets.md) remains empty pending genuine acquisitions.
