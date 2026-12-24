# [BreakHis 400x](../dataset-cards/r-e6b666cb1cb61dbc.md) [↗](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-e6b666cb1cb61dbc | inferred |
| Dataset family id | f-8b4cd8b383ea365a | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | inferred |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 9.1k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Breast tumour microscopy image | verified_present |
| Output structure | Benign or malignant class | verified_present |
| Sample representation | Breast tumour microscopy image + Benign or malignant class | verified_present |
| Annotation type | Benign or malignant class | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[BreakHis 400x study or documentation](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) — Magnification-specific view. Source total disagrees with the sum of the reported class counts. Do not distribute totals across views.

- [src-631f0f7f7771db8f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4754)
- [src-2b20b2d564e88030](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L539)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [BreakHis 400x](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/).

## Global screening

Cross-specialty · field evidence. Magnification-specific view. Source total disagrees with the sum of the reported class counts. Do not distribute totals across views. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Classification (unknown): No unique binding

## Pathology screening

Candidate · unresolved · [1](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/)

400x source table lists 1820 images. Mirror not reconciled.

Reference only, pending identity review

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumor classification | benign or malignant | Unknown |

- [related view](r-fa98f62c1452bd5e.md) — Magnification views. Avoid random image splits across the same case. [Source](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/)

[Methods and open questions](../docs/pathology_verification_report.md)
