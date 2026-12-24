# [FIVES](../dataset-cards/r-cc7d2ea7a537c89a.md) [↗](https://figshare.com/articles/dataset/FIVES_A_Fundus_Image_Dataset_for_AI-based_Vessel_Segmentation/21727913)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-cc7d2ea7a537c89a | inferred |
| Dataset family id | f-7fed461f84205652 | inferred |
| Release year | Unknown | unknown |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Vessel | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus Photo | reported |
| Reported scale | 800 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 800 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Fundus photography image | verified_present |
| Output structure | pixel masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | pixel masks | verified_present |
| Annotation granularity | pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Vessel segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | https://www.nature.com/articles/s41597-022-01564-3 | verified_present |
| Verification status | partial | inferred |
| Review notes | Unknown year; Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[FIVES — www.nature.com](https://www.nature.com/articles/s41597-022-01564-3) — Four groups of 200 including controls.

- [src-866703ce8fc902b9](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L3490)
- [src-86688cd94f76aeee](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L447)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Vessel segmentation · Fundus photography image + pixel masks · release task · ev-575cbb0286f477ba

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Vessel segmentation (derived): Fundus photography image → pixel masks

## Ophthalmology screening

Ophthalmology · partial · [1](https://www.nature.com/articles/s41597-022-01564-3)

Four groups of 200 including controls.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Vessel segmentation | pixel masks | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
