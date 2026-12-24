# [RAVIR](../dataset-cards/r-2fafa0f2bd419d3e.md) [↗](https://ravir.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-2fafa0f2bd419d3e | inferred |
| Dataset family id | f-84da85e3fc86a375 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Blood vessel | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Infrared | reported |
| Reported scale | 42 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Infrared reflectance imaging image | verified_present |
| Output structure | pixel masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | pixel masks | verified_present |
| Annotation granularity | pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Artery and vein segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[RAVIR — ravir.grand-challenge.org](https://ravir.grand-challenge.org/) — RAVIR — imaging_modality, anatomical_region, input_structure, medical_specialty, original_tasks, annotation_type, output_structure, annotation_granularity, homepage_url

- [src-31f11e86bf85d77f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L562)
- [src-43245482943f7e62](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L212)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Artery and vein segmentation · Infrared reflectance imaging image + pixel masks · release task · ev-aa1fa5ed915cf90a

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Artery and vein segmentation (derived): Infrared reflectance imaging image → pixel masks

## Ophthalmology screening

Ophthalmology · partial · [1](https://ravir.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Artery and vein segmentation | pixel masks | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
