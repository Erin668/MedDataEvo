# [OCT2017](../dataset-cards/r-ea9284da6ec5d9a0.md) [↗](https://www.kaggle.com/paultimothymooney/kermany2018/code)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ea9284da6ec5d9a0 | inferred |
| Dataset family id | f-1f20cd61df359ee0 | inferred |
| Release year | 2018 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | OCT | reported |
| Reported scale | 83.5k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Retinal OCT image | verified_present |
| Output structure | Four classes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Class label | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Retinal disease classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | CC BY-NC-SA 4.0 (Kaggle distribution) | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[OCT2017 — www.kaggle.com](https://www.kaggle.com/api/v1/datasets/view/paultimothymooney/kermany2018) — Kaggle revision 1 dates the distribution. The card calls 84495 files X-rays despite listing OCT classes. Count withheld. The Mendeley parent licence is separate.

- [src-66475574e0aea914](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L258)
- [src-5bb6fcdce928a247](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L180)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Retinal disease classification · Retinal OCT image + Four classes · Train, validation and test folders · ev-c481ce9cdb64d25b

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, supervision, target_capabilities.

- Retinal disease classification (derived): Retinal OCT image → Four classes

## Ophthalmology screening

Ophthalmology · partial · [1](https://www.kaggle.com/api/v1/datasets/view/paultimothymooney/kermany2018) [2](https://data.mendeley.com/datasets/rscbjbr9sj/3)

Kaggle revision 1 dates the distribution. The card calls 84495 files X-rays despite listing OCT classes. Count withheld. The Mendeley parent licence is separate.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Retinal disease classification | Image class | Train, validation and test folders |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
