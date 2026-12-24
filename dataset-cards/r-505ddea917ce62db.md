# [ODIR](../dataset-cards/r-505ddea917ce62db.md) [↗](https://odir2019.grand-challenge.org/dataset/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-505ddea917ce62db | inferred |
| Dataset family id | f-226c3caf032258dc | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Ocular Diseases (DR screening) | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Fundus Photo | reported |
| Reported scale | 8k | reported |
| Number of patients | 5000 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Fundus photography image | verified_present |
| Output structure | diagnostic labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | diagnostic labels | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Multi-label classification | verified_present |
| Subsequent tasks | Ocular disease classification with combined features | verified_present |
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

[ODIR — odir2019.grand-challenge.org](https://odir2019.grand-challenge.org/dataset/) — Bilateral photographs with age and diagnostic keywords.

[ODIR — www.nature.com](https://www.nature.com/articles/s41598-024-84922-y) — Bilateral photographs with age and diagnostic keywords.

- [src-c1061dbadc1007d5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L2594)
- [src-46e83c82454a2cff](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L391)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Multi-label classification · Fundus photography image + diagnostic labels · release task · ev-c76ad854cc666a3a

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Multi-label classification (derived): Fundus photography image → diagnostic labels

## Ophthalmology screening

Ophthalmology · partial · [1](https://odir2019.grand-challenge.org/dataset/)

Bilateral photographs with age and diagnostic keywords.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Multi-label classification | diagnostic labels | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
