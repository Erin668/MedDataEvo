# [VinDr-Mammo](../dataset-cards/r-4e5f070dbde02dce.md) [↗](https://physionet.org/content/vindr-mammo/1.0.0/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-4e5f070dbde02dce | inferred |
| Dataset family id | f-2d40cc6d8865c6ee | inferred |
| Release year | 2022 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Mammography | reported |
| Reported scale | 19,992 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 20000 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Four DICOM mammograms | verified_present |
| Output structure | BI-RADS ratings and finding boxes | verified_present |
| Sample representation | Four DICOM mammograms + BI-RADS ratings and finding boxes | verified_present |
| Annotation type | BI-RADS ratings and finding boxes | verified_present |
| Annotation granularity | Breast and finding | verified_present |
| Reported label | True | reported |
| Reported task | Det | reported |
| Original tasks | Classification, Detection | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Data use agreement | verified_present |
| Licence | PhysioNet Restricted Health Data License 1.5.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels, Bounding boxes (verified_present)
- Classification and recognition, Detection and localisation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[VinDr-Mammo: A large-scale benchmark dataset for computer-aided detection and diagnosis in full-field digital mammography v1.0.0](https://physionet.org/content/vindr-mammo/1.0.0/) — Four views per exam with double reading and boxes for suspicious findings.

[VinDr-Mammo study or documentation](https://www.physionet.org/content/vindr-mammo/1.0.0/) — PhysioNet access terms.

[VinDr-Mammo — Breast assessment categories and finding boxes have distinct scopes.](https://physionet.org/content/vindr-mammo/1.0.0/) — Breast assessment categories and finding boxes have distinct scopes.

- [src-65c2fe8799272725](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7362)
- [src-faff5ffd7c876e2c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L767)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective, scale.

Identity evidence: [VinDr-Mammo](https://physionet.org/content/vindr-mammo/1.0.0/).

## Global screening

Other imaging · field evidence. PhysioNet access terms. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2022.

All three primary criteria met.

- Classification (derived): Four DICOM mammograms → Breast BI-RADS rating

- Detection (derived): Four DICOM mammograms → Finding boxes
