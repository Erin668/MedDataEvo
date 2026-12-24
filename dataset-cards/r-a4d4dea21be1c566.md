# [nanni2016texture](../dataset-cards/r-a4d4dea21be1c566.md) [↗](https://figshare.com/s/d6fb591f1beb4f8efa6f)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a4d4dea21be1c566 | inferred |
| Dataset family id | f-2090538069428bb9 | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Cell Shape | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Microscopy | reported |
| Reported scale | 195 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 195 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Phase contrast microscopy image | verified_present |
| Output structure | patch class | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | patch class | verified_present |
| Annotation granularity | patch | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | RPE morphology classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399 | verified_present |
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

[nanni2016texture — journals.plos.org](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399) — Cultured cells, not patient photographs.

- [src-ea4d81495dbed782](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6626)
- [src-f6966f4d905cd9d9](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L695)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- RPE morphology classification · Phase contrast microscopy image + patch class · 1862 subwindows · ev-9ff7dcff37e2fd12

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- RPE morphology classification (derived): Phase contrast microscopy image → patch class

## Pathology screening

Excluded · [1](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399)

Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory.


[Methods and open questions](../docs/pathology_verification_report.md)

## Ophthalmology screening

Adjacent · partial · [1](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399)

Cultured cells, not patient photographs.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| RPE morphology classification | patch class | 1862 subwindows |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
