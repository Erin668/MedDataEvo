# [Chiu BOE 2014 dataset](../dataset-cards/r-de8ea20fb4fefd54.md) [↗](https://people.duke.edu/~sf59/Chiu_BOE_2014_dataset.htm)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-de8ea20fb4fefd54 | inferred |
| Dataset family id | f-9aae1003316b0707 | inferred |
| Release year | 2014 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Diabetic macular edema | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | OCT | reported |
| Reported scale | 16 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | OCT image | verified_present |
| Output structure | manual and automated markings | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | manual and automated markings | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Retinal segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Research only | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[Chiu BOE 2014 dataset — people.duke.edu](https://people.duke.edu/~sf59/Chiu_BOE_2014_dataset.htm) — Journal issue April 2015.

[Chiu BOE 2014 dataset — people.duke.edu](https://people.duke.edu/~sf59/software.html) — Duke software and data page restricts use to research. Contact the licensing office for other uses.

- [src-e51d8cdaed170455](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L17154)
- [src-a69908d79d1564a6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1450)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Retinal segmentation · OCT image + manual and automated markings · release task · ev-096a7eb0d0301269

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Retinal segmentation (derived): OCT image → manual and automated markings

## Ophthalmology screening

Ophthalmology · partial · [1](https://people.duke.edu/~sf59/Chiu_BOE_2014_dataset.htm) [2](https://people.duke.edu/~sf59/software.html)

Journal issue April 2015.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Retinal segmentation | manual and automated markings | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
