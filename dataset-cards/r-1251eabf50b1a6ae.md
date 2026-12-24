# [TIGER-wsitils](../dataset-cards/r-1251eabf50b1a6ae.md) [↗](https://tiger.grand-challenge.org/Home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-1251eabf50b1a6ae | inferred |
| Dataset family id | f-1610199ff3a9a007 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 82 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 82 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-slide image | verified_present |
| Output structure | slide score | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | slide score | verified_present |
| Annotation granularity | Slide | verified_present |
| Reported label | True | reported |
| Reported task | Reg | reported |
| Original tasks | Tumor-infiltrating lymphocyte scoring | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[TIGER-wsitils — tiger.grand-challenge.org](https://tiger.grand-challenge.org/Data/) — TIGER WSITILS. One visual score per slide.

- [src-7cac227752a3f818](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4610)
- [src-7a204c189cbc7951](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L530)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Tumor-infiltrating lymphocyte scoring · Whole-slide image + slide score · release task · ev-c11f9d866d34d190

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Tumor-infiltrating lymphocyte scoring (derived): Whole-slide image → slide score

## Pathology screening

Pathology · partial · [1](https://tiger.grand-challenge.org/Data/)

TIGER WSITILS. One visual score per slide.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumor-infiltrating lymphocyte scoring | slide score | Unknown |

- [related view](r-478458e1329d7d4f.md) — Different TIGER annotations. Shared sources do not establish exact overlap. [Source](https://tiger.grand-challenge.org/Data/)

[Methods and open questions](../docs/pathology_verification_report.md)
