# [RIADD (RFMiD)](../dataset-cards/r-c2eb9e28a83c3de5.md) [↗](https://riadd.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c2eb9e28a83c3de5 | inferred |
| Dataset family id | f-9fba72b7f7a6e267 | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Retinal Diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus Photo | reported |
| Reported scale | 3.2k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 3200 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Fundus photography image | verified_present |
| Output structure | image label, multi-label vector | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | image label, multi-label vector | verified_present |
| Annotation granularity | image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Disease risk classification, Disease identification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://www.mdpi.com/2306-5729/6/2/14 | verified_present |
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

[RIADD (RFMiD) — www.mdpi.com](https://www.mdpi.com/2306-5729/6/2/14) — 46 conditions.

- [src-d372bfee1d4513b4](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L2610)
- [src-b34c08e94a3872f2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L392)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Disease identification · Fundus photography image + multi-label vector · release task · ev-b53a100b0d81a277
- Disease risk classification · Fundus photography image + image label · release task · ev-b53a100b0d81a277

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Disease identification (derived): Fundus photography image → multi-label vector

- Disease risk classification (derived): Fundus photography image → image label

## Ophthalmology screening

Ophthalmology · partial · [1](https://www.mdpi.com/2306-5729/6/2/14)

46 conditions.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Disease risk classification | image label | Unknown |
| Disease identification | multi-label vector | Unknown |

- [related_view](r-e34c0bfb94c4a35c.md) — Shared benchmark or possible mirror. Sample identity and overlap must be checked separately. [Source](https://www.mdpi.com/2306-5729/6/2/14)

[Methods and open questions](../docs/ophthalmology_verification_report.md)
