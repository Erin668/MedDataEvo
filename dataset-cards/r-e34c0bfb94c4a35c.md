# [RFMiD](../dataset-cards/r-e34c0bfb94c4a35c.md) [↗](https://riadd.grand-challenge.org/download-all-classes/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-e34c0bfb94c4a35c | inferred |
| Dataset family id | f-99b6dd066c0f2ed3 | inferred |
| Release year | Unknown | unknown |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Ophthalmic Diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus | reported |
| Reported scale | 3,200 | reported |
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
| Subsequent tasks | Multi-label disease classification | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Unknown year; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [MuReD](../dataset-cards/r-8217e7dab772088d.md) [↗](https://data.mendeley.com/datasets/pc4mb3h8hz/1) | derived_from | [RFMiD](../dataset-cards/r-e34c0bfb94c4a35c.md) [↗](https://riadd.grand-challenge.org/download-all-classes/) | [MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable.](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) — MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable. |

## Evidence

Latest verified release field: 2026-12-22

[RFMiD — www.mdpi.com](https://www.mdpi.com/2306-5729/6/2/14) — RFMiD — imaging_modality, anatomical_region, input_structure, medical_specialty, disease, number_of_images, publication_year, original_tasks, annotation_type, output_structure, annotation_granularity

[RFMiD — api.datacite.org](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) — RFMiD — subsequent_tasks

- [src-8b058486184d5e9d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7442)
- [src-17fcf4ba491fa3df](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L772)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Disease identification · Fundus photography image + multi-label vector · release task · ev-6a78b353380a9a30
- Disease risk classification · Fundus photography image + image label · release task · ev-6a78b353380a9a30

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Disease identification (derived): Fundus photography image → multi-label vector

- Disease risk classification (derived): Fundus photography image → image label

## Ophthalmology screening

Ophthalmology · partial · [1](https://www.mdpi.com/2306-5729/6/2/14)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Disease risk classification | image label | Unknown |
| Disease identification | multi-label vector | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
