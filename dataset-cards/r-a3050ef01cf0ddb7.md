# [CuRIOUS2022](../dataset-cards/r-a3050ef01cf0ddb7.md) [↗](https://curious2022.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a3050ef01cf0ddb7 | inferred |
| Dataset family id | f-0fae38c79172eb0f | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Low-grade gliomas | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US/MR | reported |
| Reported scale | 33 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Preoperative contrast T1 and FLAIR with intraoperative ultrasound | verified_present |
| Output structure | Ultrasound tumour and resection cavity masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Brain shift with Intraoperative Ultrasound - Segmentation tasks - Grand Challenge](https://curious2022.grand-challenge.org/data/) — Shared coordinate frame. MRI and ultrasound category views must not be summed.

- [src-4ba61629592f575e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16770)
- [src-419ccec9dcbc2d34](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1413)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Task unresolved · No common active claim for task and structures · release task · ev-0210a99e6c4d9c34

## Global screening

Ultrasound · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, original_tasks, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Brain MRI screening

Multiple Modalities · partial · [1](https://curious2022.grand-challenge.org/data/)

Shared coordinate frame. MRI and ultrasound category views must not be summed.


[Methods and open questions](../docs/brain_mri_verification_report.md)
