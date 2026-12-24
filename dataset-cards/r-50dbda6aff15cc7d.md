# [TN-SCUI2020](../dataset-cards/r-50dbda6aff15cc7d.md) [↗](https://tn-scui2020.grand-challenge.org/Home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-50dbda6aff15cc7d | inferred |
| Dataset family id | f-9cd236d7cc5246b9 | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Thyroid | reported |
| Organ | Unknown | unknown |
| Reported condition | Leukemia | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US | reported |
| Reported scale | 3.6k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Thyroid ultrasound image | verified_present |
| Output structure | Benign or malignant class and nodule outline | verified_present |
| Sample representation | Thyroid ultrasound image + Benign or malignant class and nodule outline | verified_present |
| Annotation type | Benign or malignant class and nodule outline | verified_present |
| Annotation granularity | Image and pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Classification, Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels, Pixel-level or voxel-level masks (verified_present)
- Classification and recognition, Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Home - Thyroid Nodule Segmentation and Classification - Grand Challenge](https://tn-scui2020.grand-challenge.org/Home/) — Nodule classification and contour delineation share source images.

- [src-8b8d1d30ad9ab84f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5618)
- [src-471c399af645ddf6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L606)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [TN-SCUI2020](https://tn-scui2020.grand-challenge.org/Home/).

## Global screening

Ultrasound · field evidence. Nodule classification and contour delineation share source images. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Classification (unknown): No unique binding

- Segmentation (unknown): No unique binding
