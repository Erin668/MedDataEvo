# [LAG](../dataset-cards/r-7d7dfa06de8533ea.md) [↗](https://github.com/smilell/AG-CNN)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-7d7dfa06de8533ea | inferred |
| Dataset family id | f-5f589c614275a1d9 | inferred |
| Release year | Unknown | unknown |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | NA | reported |
| Organ | Unknown | unknown |
| Reported condition | Glaucoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus Photo | reported |
| Reported scale | 0 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 11760 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Fundus photography image | verified_present |
| Output structure | image label | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | image label | verified_present |
| Annotation granularity | image | verified_present |
| Reported label | True | reported |
| Reported task | NA | reported |
| Original tasks | Glaucoma screening | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Unknown year; Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[LAG — github.com](https://github.com/smilell/AG-CNN) — Suspicion labels. Check availability of subsets separately.

- [src-1612a21c0d95f638](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L3442)
- [src-60dc5936e20aea6f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L444)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Glaucoma screening · Fundus photography image + image label · release task · ev-a675efbc105d1ef3

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Glaucoma screening (derived): Fundus photography image → image label

## Ophthalmology screening

Ophthalmology · partial · [1](https://github.com/smilell/AG-CNN)

Suspicion labels. Check availability of subsets separately.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Glaucoma screening | image label | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
