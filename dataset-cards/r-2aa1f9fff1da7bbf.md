# [MSSEG 2016](../dataset-cards/r-2aa1f9fff1da7bbf.md) [↗](https://portal.fli-iam.irisa.fr/msseg-challenge/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-2aa1f9fff1da7bbf | inferred |
| Dataset family id | f-847ab42544ac8979 | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Multiple sclerosis | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 15 | reported |
| Number of patients | 53 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | FLAIR MRI | verified_present |
| Output structure | Consensus lesion masks | verified_present |
| Sample representation | FLAIR MRI + Consensus lesion masks | verified_present |
| Annotation type | Consensus lesion masks | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Lesion segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Multiple sclerosis lesions segmentation from multiple experts: The MICCAI 2016 challenge dataset.](https://pubmed.ncbi.nlm.nih.gov/34563682/) — Seven experts delineated lesions with T2 checks.

- [src-c53ccccf31cfc89e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12450)
- [src-bc61a04f12f22516](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1117)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- Lesion segmentation (direct): FLAIR MRI → Consensus lesion masks

## Brain MRI screening

Brain Mri · partial · [1](https://pubmed.ncbi.nlm.nih.gov/34563682/)

Seven experts delineated lesions with T2 checks.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Lesion segmentation | Consensus lesion masks | Unknown |


[Methods and open questions](../docs/brain_mri_verification_report.md)
