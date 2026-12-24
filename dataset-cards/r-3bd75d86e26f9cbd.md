# [MRL Eye Gender](../dataset-cards/r-3bd75d86e26f9cbd.md) [↗](http://mrl.cs.vsb.cz/eyedataset)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-3bd75d86e26f9cbd | inferred |
| Dataset family id | f-1d2aa4d9baf5e373 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Infrared Reflectance Imaging | reported |
| Reported scale | 84,898 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 84898 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Infrared eye photography image | verified_present |
| Output structure | gender | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | gender | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Attribute recognition | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[MRL Eye Gender — mrl.cs.vsb.cz](https://mrl.cs.vsb.cz/eyedataset.html) — Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis.

- [src-12b99b59fd70ed7b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7330)
- [src-3f84b791d433abaf](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L765)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Attribute recognition · Infrared eye photography image + gender · release task · ev-e1af47efeae3d06d

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Attribute recognition (derived): Infrared eye photography image → gender

## Ophthalmology screening

Adjacent · partial · [1](https://mrl.cs.vsb.cz/eyedataset.html)

Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Attribute recognition | gender | Unknown |

- [related_view](r-664ebf8d625cc24f.md) — Shared benchmark or possible mirror. Sample identity and overlap must be checked separately. [Source](https://mrl.cs.vsb.cz/eyedataset.html)

[Methods and open questions](../docs/ophthalmology_verification_report.md)
