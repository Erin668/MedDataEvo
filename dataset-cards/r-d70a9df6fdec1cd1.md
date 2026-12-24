# [PAIP2021](../dataset-cards/r-d70a9df6fdec1cd1.md) [↗](https://paip2021.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-d70a9df6fdec1cd1 | inferred |
| Dataset family id | f-484e52b766d7d376 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Colon, Prostate | reported |
| Organ | Unknown | unknown |
| Reported condition | Colon/Prostate Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (WSI) | reported |
| Reported scale | 150 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-slide image | verified_present |
| Output structure | invasion status | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | invasion status | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Det | reported |
| Original tasks | Perineural invasion detection | verified_present |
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
- Detection and localisation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[PAIP2021 — paip2021.grand-challenge.org](https://paip2021.grand-challenge.org/) — Documented imaging_modality, input_structure, medical_specialty, disease, original_tasks, annotation_type, output_structure

- [src-84cad58bc98580a0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L3874)
- [src-bfedffc0be8747ee](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L484)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Perineural invasion detection · Whole-slide image + invasion status · release task · ev-9f99f9e51314ada1

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Perineural invasion detection (derived): Whole-slide image → invasion status

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://paip2021.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Perineural invasion detection | invasion status | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
