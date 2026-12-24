# [RETOUCH](../dataset-cards/r-191eef62af0de7ea.md) [↗](https://retouch.grand-challenge.org/Home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-191eef62af0de7ea | inferred |
| Dataset family id | f-e0592ba46c3664d2 | inferred |
| Release year | 2017 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Retinal diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | OCT | reported |
| Reported scale | 112 | reported |
| Number of patients | 112 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | 112 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | OCT volume | verified_present |
| Output structure | fluid presence, voxel masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | fluid presence, voxel masks | verified_present |
| Annotation granularity | voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Fluid detection, Fluid segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://optima.meduniwien.ac.at/wp-content/uploads/2021/12/2019_HBogunovic_RETOUCH_IEEETransactions_preprint.pdf | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[RETOUCH — optima.meduniwien.ac.at](https://optima.meduniwien.ac.at/wp-content/uploads/2021/12/2019_HBogunovic_RETOUCH_IEEETransactions_preprint.pdf) — 70 training volumes. Macula centered.

- [src-33715abeac02c79c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L17042)
- [src-2f0f6a4bf6abe117](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1443)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Fluid detection · OCT volume + fluid presence · release task · ev-458e8ddf90a4dde0
- Fluid segmentation · OCT volume + voxel masks · release task · ev-458e8ddf90a4dde0

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Fluid detection (derived): OCT volume → fluid presence

- Fluid segmentation (derived): OCT volume → voxel masks

## Ophthalmology screening

Ophthalmology · partial · [1](https://optima.meduniwien.ac.at/wp-content/uploads/2021/12/2019_HBogunovic_RETOUCH_IEEETransactions_preprint.pdf)

70 training volumes. Macula centered.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Fluid detection | fluid presence | Unknown |
| Fluid segmentation | voxel masks | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
