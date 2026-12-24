# [CALGB50303](../dataset-cards/r-b901d7bc56b1cf0b.md) [↗](https://www.cancerimagingarchive.net/collection/calgb50303/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-b901d7bc56b1cf0b | inferred |
| Dataset family id | f-3d66f0aa3ee46348 | inferred |
| Release year | 2021 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Chest/ Abdomen/ Pelvis | reported |
| Organ | Unknown | unknown |
| Reported condition | Diffuse Large B-Cell Lymphoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | PET/CT | reported |
| Reported scale | 155 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 513669 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Controlled access | verified_present |
| Licence | NIH Controlled Data Access Policy | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [CALGB50303-Tumor-Annotations](../dataset-cards/r-0b4b91f503d243e3.md) [↗](https://www.cancerimagingarchive.net/analysis-result/calgb50303-tumor-annotations/) | derived_from | [CALGB50303](../dataset-cards/r-b901d7bc56b1cf0b.md) [↗](https://www.cancerimagingarchive.net/collection/calgb50303/) | [Longitudinal tumour annotations](https://www.cancerimagingarchive.net/analysis-result/calgb50303-tumor-annotations/) — Archive explicitly describes annotations derived from CALGB50303. |

## Evidence

Latest verified release field: 2026-12-24

[CALGB50303 - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/calgb50303/) — CALGB50303 archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. Repeated inventory view. Do not pool.

- [src-0d3a6d00d0d1cc72](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16002)
- [src-173dedc35e1eb5c6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1352)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: scale, reuse.

Identity evidence: [CALGB50303](https://www.cancerimagingarchive.net/collection/calgb50303/).

## Global screening

PET · field evidence. CALGB50303 archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. Repeated inventory view. Do not pool. [Methods](../docs/phase2_verification.md)

- [CALGB50303 archive total](https://www.cancerimagingarchive.net/collection/calgb50303/) — 155 Human subjects

- [Images (component)](https://www.cancerimagingarchive.net/collection/calgb50303/) — 610 studies

- [Images (component)](https://www.cancerimagingarchive.net/collection/calgb50303/) — 1,944 series

- [Images (component)](https://www.cancerimagingarchive.net/collection/calgb50303/) — 513,669 images

- [Images (component)](https://www.cancerimagingarchive.net/collection/calgb50303/) — 155 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: input_structure, original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Mixed Collection · component_only · [1](https://www.cancerimagingarchive.net/collection/calgb50303/)

Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count.

[Mixed collection or subset](https://www.cancerimagingarchive.net/collection/calgb50303/) — modality CT


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Review Queue · unresolved · Source not established

Abdominal CT series coverage, edition or primary evidence pending. See the original record.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
