# [WMH](../dataset-cards/r-fce90d488d7a76ec.md) [↗](https://wmh.isi.uu.nl/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-fce90d488d7a76ec | inferred |
| Dataset family id | f-ed439d4000663caf | inferred |
| Release year | 2017 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | White matter hyperintensities | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 170 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | T1 and FLAIR MRI | verified_present |
| Output structure | White matter hyperintensity masks | verified_present |
| Sample representation | T1 and FLAIR MRI + White matter hyperintensity masks | verified_present |
| Annotation type | White matter hyperintensity masks | verified_present |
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

[Standardized Assessment of Automatic Segmentation of White Matter Hyperintensities and Results of the WMH Segmentation Challenge.](https://pubmed.ncbi.nlm.nih.gov/30908194/) — Manual training masks and multi-scanner testing.

- [src-75b5e5e3d02b3f08](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12594)
- [src-30999bc48ab72eb0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1126)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- Segmentation (direct): T1 and FLAIR MRI → White matter hyperintensity masks

## Brain MRI screening

Brain Mri · partial · [1](https://pubmed.ncbi.nlm.nih.gov/30908194/)

Manual training masks and multi-scanner testing.

| Reported subset | Unit | Count |
|---|---|---|
| Training | image sets | 60 |
| Test | image sets | 110 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | White matter hyperintensity masks | Unknown |


[Methods and open questions](../docs/brain_mri_verification_report.md)
