# [MITOS-ATYPIA-14](../dataset-cards/r-ad54b8bf1f595cc2.md) [↗](https://mitos-atypia-14.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ad54b8bf1f595cc2 | inferred |
| Dataset family id | f-107873436beb0da9 | inferred |
| Release year | 2013 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Biopsy slides | reported |
| Reported scale | 1,420 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Histology image | verified_present |
| Output structure | cell locations, atypia grade | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | cell locations, atypia grade | verified_present |
| Annotation granularity | Object, Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Mitotic figure detection, Nuclear atypia grading | verified_present |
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

[MITOS-ATYPIA-14 — mitos-atypia-14.grand-challenge.org](https://mitos-atypia-14.grand-challenge.org/) — Documented imaging_modality, input_structure, medical_specialty, anatomical_region, disease, original_tasks, annotation_type, output_structure, annotation_granularity

- [src-913dadc7c955ab73](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7346)
- [src-ac62ae1a43b94da3](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L766)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Mitotic figure detection · Histology image + cell locations · release task · ev-f5c9b3c03acb02a4
- Nuclear atypia grading · Histology image + atypia grade · release task · ev-f5c9b3c03acb02a4

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Mitotic figure detection (derived): Histology image → cell locations

- Nuclear atypia grading (derived): Histology image → atypia grade

## Pathology screening

Pathology · partial · [1](https://mitos-atypia-14.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Mitotic figure detection | cell locations | Unknown |
| Nuclear atypia grading | atypia grade | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
