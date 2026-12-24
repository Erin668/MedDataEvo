# [Cataract-1K](../dataset-cards/r-c8fe2dbf9c09d0e4.md) [↗](https://github.com/Negin-Ghamsarian/Cataract-1K)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c8fe2dbf9c09d0e4 | inferred |
| Dataset family id | f-1f588cd50d8de47a | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina, Iris, Pupil | reported |
| Organ | Unknown | unknown |
| Reported condition | surgical phase, instrument, abnormality | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Microscopy | reported |
| Reported scale | 2256 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | 1000 | verified_present |
| Number of qa pairs | Unknown | unknown |
| Input structure | Ophthalmic surgical video sequence | verified_present |
| Output structure | phase labels, pixel masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | phase labels, pixel masks | verified_present |
| Annotation granularity | Phase and pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg, Det, Cls | reported |
| Original tasks | Phase recognition, Anatomy and instrument segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Medical videos (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Detection and localisation, Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[Cataract-1K — github.com](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md) — Collected 2021 to 2023. These are acquisition years.

- [src-3b1e2aad71efa586](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L18002)
- [src-44ca38763ab21666](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1520)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: mixed. Eligible analyses: none.

- Anatomy and instrument segmentation · Temporal sampling unit requires confirmation · 2256 frames from 30 videos · ev-611f163d8245118e
- Phase recognition · Ophthalmic surgical video sequence + phase labels · 56 videos · ev-611f163d8245118e

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Anatomy and instrument segmentation (unknown): Temporal sampling unit requires confirmation

- Phase recognition (derived): Ophthalmic surgical video sequence → phase labels

## Endoscopy screening

Excluded · [1](https://github.com/Negin-Ghamsarian/Cataract-1K) [2](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md)

Ophthalmic imaging or surgery. No endoscopic stream identified in screening.


[Methods and open questions](../docs/endoscopy_verification_report.md)

## Ophthalmology screening

Ophthalmology · partial · [1](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md)

Collected 2021 to 2023. These are acquisition years.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Phase recognition | phase labels | 56 videos |
| Anatomy and instrument segmentation | pixel masks | 2256 frames from 30 videos |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
