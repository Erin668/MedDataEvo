# [LC25000](../dataset-cards/r-cafde5da9e4f68bb.md) [↗](https://opendatalab.com/LC25000)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-cafde5da9e4f68bb | inferred |
| Dataset family id | f-76161449aa9d044c | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Colon | reported |
| Organ | Unknown | unknown |
| Reported condition | Lung and Colon Tissue | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 25k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 25000 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Histology image | verified_present |
| Output structure | five classes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | five classes | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Tissue classification | verified_present |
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

[LC25000 — arxiv.org](https://arxiv.org/abs/1912.12142) — 5000 images per class. Augmented images are not independent cases.

- [src-d1ef6c7b47b72539](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4242)
- [src-213c4c0aa68e2240](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L507)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Tissue classification · Histology image + five classes · release task · ev-53d5f8fa4191d16b

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Tissue classification (derived): Histology image → five classes

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://arxiv.org/abs/1912.12142)

5000 images per class. Augmented images are not independent cases. Imported mirror contents not independently compared.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tissue classification | five classes | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
