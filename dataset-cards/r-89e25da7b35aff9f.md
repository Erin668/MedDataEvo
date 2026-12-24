# [cSeg-2022](../dataset-cards/r-89e25da7b35aff9f.md) [↗](https://tarheels.live/cseg2022/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-89e25da7b35aff9f | inferred |
| Dataset family id | f-3296bab171d2b621 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Cerebellum | reported |
| Organ | Unknown | unknown |
| Reported condition | Normal development | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 33 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Infant MRI | verified_present |
| Output structure | Cerebellum segmentation | verified_present |
| Sample representation | Infant MRI + Cerebellum segmentation | verified_present |
| Annotation type | Cerebellum segmentation | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[cSeg-2022](https://tarheels.live/cseg2022/) — Cross-time-point cerebellum challenge.

- [src-256adb1b8608a992](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L14162)
- [src-395cea99d915f38c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1224)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- Segmentation (direct): Infant MRI → Cerebellum segmentation

## Brain MRI screening

Brain Mri · partial · [1](https://tarheels.live/cseg2022/)

Cross-time-point cerebellum challenge.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Cerebellum segmentation | Cerebellum |


[Methods and open questions](../docs/brain_mri_verification_report.md)
