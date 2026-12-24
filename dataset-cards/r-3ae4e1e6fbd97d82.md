# [iSeg2017](../dataset-cards/r-3ae4e1e6fbd97d82.md) [↗](https://iseg2017.web.unc.edu/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-3ae4e1e6fbd97d82 | inferred |
| Dataset family id | f-a93896262a67ca50 | inferred |
| Release year | 2017 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Neurodevelopmental conditions | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 23 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Infant MRI | verified_present |
| Output structure | Infant brain segmentation | verified_present |
| Sample representation | Infant MRI + Infant brain segmentation | verified_present |
| Annotation type | Infant brain segmentation | verified_present |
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

[iSeg2017](https://iseg2017.web.unc.edu/) — Six-month infant cohort.

- [src-a6cc54e70dc09f61](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L14066)
- [src-109bbd1282f6dc84](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1218)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [iSeg2017](https://iseg2017.web.unc.edu/).

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Segmentation (direct): Infant MRI → Infant brain segmentation

## Brain MRI screening

Brain Mri · partial · [1](https://iseg2017.web.unc.edu/)

Six-month infant cohort.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Infant brain segmentation | Infant brain |


[Methods and open questions](../docs/brain_mri_verification_report.md)
