# Phase 2A evidence audit

The local baseline includes the abdominal CT review on top of ffab7b2. It contains 1143 releases, 1009 families, 460 partially verified releases and 397 eligible structure pairs. Baseline readiness applies the new criteria retrospectively using the original identity set. Direct field counts exclude derived samples.

| Indicator | Before | After |
|---|---|---|
| access_type | 149 | 358 |
| dataset_name | 1 | 527 |
| homepage_url | 171 | 544 |
| input_structure | 452 | 635 |
| licence | 135 | 370 |
| original_tasks | 420 | 587 |
| output_structure | 418 | 547 |
| release_year | 131 | 435 |
| representation | 21 | 46 |
| sample_representation | 21 | 149 |
| supervision | 28 | 167 |
| target_capabilities | 29 | 189 |
| Outstanding review issues | 919 | 838 |
| Derived sample releases | 0 | 332 |
| Fully verified | 0 | 4 |
| Analysis ready | 1 | 226 |
| Verified families | 1 | 3 |
| Unresolved identity | 1142 | 616 |
| Missing direct core fields | 1143 | 1130 |
| Below strict verification | 1143 | 1139 |


## Sample audit

Of 401 eligible releases, 4 gained directly documented samples (1 with an additional unresolved task), 322 have complete derived task coverage, 10 have both derived and unresolved tasks and 65 require review throughout. The 416 derived task rows carry no additional observations.

## Direct core coverage

| Catalogue alias | Strict status | Review notes |
|---|---|---|
| ISIC18 | partial | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. |
| ISIC20 | partial | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. |
| ISIC16 | partial | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. |
| ISIC17 | partial | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. |
| Derm7pt | partial | First documented download in the reviewed author sources is in 2018. Lesion cases are neither image nor patient counts. |
| ISIC19 | partial | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. |
| PAD-UFES-20 | partial | No complete count of non-missing clinical feature values. |
| CATCH | partial | Animal subjects are excluded from human patient counts. |
| HAM10000 | partial | Patient count and image-level correspondence across editions remain unknown. |
| CT-ORG | verified | Check identity, dates, units, task scope and rights |
| MIMIC-Ext-MIMIC-CXR-VQA | verified | Check identity, dates, units, task scope and rights |
| MS-CXR v0.1 | verified | Check identity, dates, units, task scope and rights |
| MS-CXR-T v1.0.0 | verified | Check identity, dates, units, task scope and rights |


## Screening

The strict rule requires ten directly verified fields and no open review issues. Releases with direct core coverage and open issues remain partial. Outstanding review issues count the pipeline queue before the standard review reminder.

The six requested inventories contain 1034 screenings across 843 unique release IDs. Including the abdominal CT and brain MRI columns yields 1110 screened releases. A local exclusion has no global veto. A component establishes only its stated scope. Evidence unavailable means no active release field claim. Unresolved identity means no verified name. A strict decision still depends on outstanding review issues after all core fields are established.

KiTS and FLARE have explicit series membership from [KiTS organizers](https://kits-challenge.org/kits23/) and [FLARE organizers](https://github.com/JunMa11/FLARE). Family assignments are independent of [relationships](../data/processed/relationship.json). The [evolution graph](evolution/README.md) separately records reannotation, benchmark construction and shared observations. Overlap cannot establish family identity.

[Readiness](analysis_readiness.md) · [Sample rules](sample_representation_guidelines.md) · [Screening ledger](../data/exports/global_screening_ledger.csv) · [Core gaps](../data/exports/unresolved_core_fields.csv) · [Three axes](../data/exports/research_axes.jsonl)
