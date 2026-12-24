# [LYON19](../dataset-cards/r-feb3cedf46d247af.md) [↗](https://lyon19.grand-challenge.org)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-feb3cedf46d247af | inferred |
| Dataset family id | f-0b85d35846ad23b2 | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Lymphocyte | reported |
| Organ | Unknown | unknown |
| Reported condition | Lymphocytes | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 441 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Immunohistochemistry image | verified_present |
| Output structure | cell locations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | cell locations | verified_present |
| Annotation granularity | Object | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Lymphocyte detection | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[LYON19 — lyon19.grand-challenge.org](https://lyon19.grand-challenge.org/Data/) — Documented imaging_modality, input_structure, medical_specialty, anatomical_region, disease, original_tasks, annotation_type, output_structure, annotation_granularity

- [src-2b4fb4d6307474b0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4178)
- [src-4550cbe23c0f5e82](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L503)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Lymphocyte detection · Immunohistochemistry image + cell locations · release task · ev-cd7e9cbe326e1e14

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Lymphocyte detection (derived): Immunohistochemistry image → cell locations

## Pathology screening

Pathology · partial · [1](https://lyon19.grand-challenge.org/Data/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Lymphocyte detection | cell locations | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
