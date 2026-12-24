# [PAIP2023](../dataset-cards/r-ee0e4f5f82ac27ee.md) [↗](https://2023paip.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ee0e4f5f82ac27ee | inferred |
| Dataset family id | f-3320b9af28f8da0c | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Pancreas | reported |
| Organ | Pancreas | inferred |
| Reported condition | Pancreatic Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 103 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-slide image | verified_present |
| Output structure | cellularity | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | cellularity | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Pancreatic tumor cellularity estimation, Colon transfer evaluation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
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

[PAIP2023 — 2023paip.grand-challenge.org](https://2023paip.grand-challenge.org/) — Documented imaging_modality, input_structure, medical_specialty, anatomical_region, disease, original_tasks, annotation_type, output_structure

- [src-a4288a36fa9cbd05](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4994)
- [src-739b86967c958eb5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L554)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Colon transfer evaluation · Task output is not isolated in the verified claim · release task · ev-ccb0be456048ce67
- Pancreatic tumor cellularity estimation · Task output is not isolated in the verified claim · release task · ev-ccb0be456048ce67

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Colon transfer evaluation (unknown): Task output is not isolated in the verified claim

- Pancreatic tumor cellularity estimation (unknown): Task output is not isolated in the verified claim

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://2023paip.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Pancreatic tumor cellularity estimation | cellularity | Unknown |
| Colon transfer evaluation | cellularity | Unknown |

- [related view](r-f6673bc60a63464f.md) — Shared PAIP challenge page. [Source](https://2023paip.grand-challenge.org/)

[Methods and open questions](../docs/pathology_verification_report.md)
