# [SinaFarsiu-010-Rabbani_IOVS_2014](../dataset-cards/r-c9cddc85e5bbecfc.md) [↗](https://people.duke.edu/~sf59/software.html)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c9cddc85e5bbecfc | inferred |
| Dataset family id | f-b7cd071d670d4913 | inferred |
| Release year | 2015 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | OCT | reported |
| Reported scale | 24 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Fluorescein angiography image | verified_present |
| Output structure | lesion regions | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | lesion regions | verified_present |
| Annotation granularity | lesion | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Leakage segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Research only | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[SinaFarsiu-010-Rabbani_IOVS_2014 — people.duke.edu](https://people.duke.edu/~sf59/software.html) — SinaFarsiu-010-Rabbani_IOVS_2014 — imaging_modality, anatomical_region, input_structure, medical_specialty, disease, original_tasks, annotation_type, output_structure, annotation_granularity

[SinaFarsiu-010-Rabbani_IOVS_2014 — people.duke.edu](https://people.duke.edu/~sf59/software.html) — Duke software and data page restricts use to research. Contact the licensing office for other uses.

- [src-49a78f7b1933b7d0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L482)
- [src-1c307495190498ac](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L194)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Leakage segmentation · Fluorescein angiography image + lesion regions · release task · ev-ff00159ca0fb936b

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Leakage segmentation (derived): Fluorescein angiography image → lesion regions

## Ophthalmology screening

Ophthalmology · partial · [1](https://people.duke.edu/~sf59/software.html)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Leakage segmentation | lesion regions | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
