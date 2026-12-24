# [TCGA-LUSC](../dataset-cards/r-d122e2fc2f5b0dbf.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-lusc/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-d122e2fc2f5b0dbf | inferred |
| Dataset family id | f-0eaa65c493a7fe3e | inferred |
| Release year | 2015 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/ PET | reported |
| Reported scale | 37 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 36518 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | False | reported |
| Reported task | Cls | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[TCGA-LUSC - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — TCGA-LUSC archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. Repeated inventory view. Do not pool.

- [src-5fcf7aa1fee1ff2d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9298)
- [src-b8d38d5323997c62](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L907)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: scale.

Identity evidence: [TCGA-LUSC](https://www.cancerimagingarchive.net/collection/tcga-lusc/).

## Global screening

CT and X-ray · field evidence. TCGA-LUSC archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. Repeated inventory view. Do not pool. [Methods](../docs/phase2_verification.md)

- [TCGA-LUSC archive total](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — 37 Human subjects

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — 74 studies

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — 279 series

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — 36,518 images

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — 37 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: input_structure, original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Mixed Collection · component_only · [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/)

Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred.

[Collection inventory](https://www.cancerimagingarchive.net/collection/tcga-lusc/) — modality CT, subjects 37, version_1_update 2015, imaging_file_licence CC BY 3.0


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Linked Cohort · unresolved · [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/)

TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue.


[Methods and open questions](../docs/pathology_verification_report.md)
