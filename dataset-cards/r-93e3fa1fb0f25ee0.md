# [MSSEG-2](../dataset-cards/r-93e3fa1fb0f25ee0.md) [↗](https://portal.fli-iam.irisa.fr/msseg-2/data/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-93e3fa1fb0f25ee0 | inferred |
| Dataset family id | f-4d3255238b946ce7 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Multiple sclerosis | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 100 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Serial FLAIR MRI pair | verified_present |
| Output structure | New lesion delineations | verified_present |
| Sample representation | Serial FLAIR MRI pair + New lesion delineations | verified_present |
| Annotation type | New lesion delineations | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | New lesion detection | verified_present |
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

[Performances of experts and automated methods on new multiple sclerosis lesions detection: insights from the MSSeg2 challenge.](https://pubmed.ncbi.nlm.nih.gov/42168373/) — New lesions require paired time points.

- [src-8982bb45cb1a8c86](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12434)
- [src-92858cf4d75bfe3e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1116)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- New lesion detection (direct): Serial FLAIR MRI pair → New lesion delineations

## Brain MRI screening

Brain Mri · partial · [1](https://pubmed.ncbi.nlm.nih.gov/42168373/)

New lesions require paired time points.

| Reported subset | Unit | Count |
|---|---|---|
| Study | FLAIR pairs | 100 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| New lesion detection | New lesion delineations | Unknown |


[Methods and open questions](../docs/brain_mri_verification_report.md)
