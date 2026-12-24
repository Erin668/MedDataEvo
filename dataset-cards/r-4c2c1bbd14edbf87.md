# [AO-SLO Photoreceptor Seg.](../dataset-cards/r-4c2c1bbd14edbf87.md) [↗](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-4c2c1bbd14edbf87 | inferred |
| Dataset family id | f-e92b7a58079be233 | inferred |
| Release year | 2013 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | AO-SLO Cone Photoreceptor | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus | reported |
| Reported scale | 840 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Adaptive optics scanning laser ophthalmoscopy image | verified_present |
| Output structure | cell markings | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | cell markings | verified_present |
| Annotation granularity | cell | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Cone segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Research only | verified_present |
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

[AO-SLO Photoreceptor Seg. — people.duke.edu](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm) — AO-SLO Photoreceptor Seg. — imaging_modality, anatomical_region, input_structure, medical_specialty, publication_year, original_tasks, annotation_type, output_structure, annotation_granularity

[AO-SLO Photoreceptor Seg. — people.duke.edu](https://people.duke.edu/~sf59/software.html) — Duke software and data page restricts use to research. Contact the licensing office for other uses.

- [src-51b9ffccb13093e9](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L2898)
- [src-2e0063cc92850852](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L410)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Cone segmentation · Adaptive optics scanning laser ophthalmoscopy image + cell markings · release task · ev-2f2ce80f9f627355

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Cone segmentation (derived): Adaptive optics scanning laser ophthalmoscopy image → cell markings

## Ophthalmology screening

Ophthalmology · partial · [1](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm) [2](https://people.duke.edu/~sf59/software.html)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Cone segmentation | cell markings | Unknown |

- [related_view](r-7cad4ac94030afbd.md) — Shared benchmark or possible mirror. Sample identity and overlap must be checked separately. [Source](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm)

[Methods and open questions](../docs/ophthalmology_verification_report.md)
