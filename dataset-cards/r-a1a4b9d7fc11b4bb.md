# [RIDER-LungCT-Seg](../dataset-cards/r-a1a4b9d7fc11b4bb.md) [↗](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a1a4b9d7fc11b4bb | inferred |
| Dataset family id | f-d79d7aaef113f654 | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 31 | reported |
| Number of patients | 31 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | RIDER repeat CT | verified_present |
| Output structure | Gross tumour delineations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Gross tumour delineations | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Tumour segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Tumour contours for a subset of repeat examinations | verified_present |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (verified_present)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [RIDER-LungCT-Seg](../dataset-cards/r-a1a4b9d7fc11b4bb.md) [↗](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) | derived_from | [RIDER Lung CT](../dataset-cards/r-d0aef039628b45b7.md) [↗](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) | [Tumour contours for a subset of repeat examinations](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Tumour contours for a subset of repeat examinations |

## Evidence

Latest verified release field: 2026-12-24

[RIDER-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = RIDER repeat CT, output structure = Gross tumour delineations, annotation type = &#91;'Gross tumour delineations'&#93;, annotation granularity = Voxel, original tasks = &#91;'Tumour segmentation'&#93;, number of patients = 31, disease = &#91;'Non-small cell lung cancer'&#93;, homepage url = https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/

[RIDER-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Documented release year = 2020

[RIDER-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Documented licence = CC BY 3.0, access type = TCIA download under stated file licence

[RIDER-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Tumour contours for a subset of repeat examinations

[RIDER-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Documented original data source = RIDER Lung CT

[RIDER-LUNGCT-SEG - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — RIDER-LUNGCT-SEG archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

[RIDER-LungCT-Seg — Tumour segmentation. Automatic delineation is distinct from clinician annotation.](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — Tumour segmentation. Automatic delineation is distinct from clinician annotation.

- [src-13855d08e7f875ca](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11298)
- [src-4127d0244d5b2da5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1032)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, objective, scale, reuse.

Identity evidence: [RIDER-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/).

- Tumour segmentation · RIDER repeat CT + Gross tumour delineations · release task · ev-5ea3589503562ef6

## Global screening

CT and X-ray · field evidence. RIDER-LUNGCT-SEG archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [RIDER-LUNGCT-SEG archive total](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — 31 Human subjects

- [Gross Tumor Volume Segmentation - (component)](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — 43 studies

- [Gross Tumor Volume Segmentation - (component)](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — 118 series

- [Gross Tumor Volume Segmentation - (component)](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — 118 images

- [Gross Tumor Volume Segmentation - (component)](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) — 31 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 101. First documented availability: unresolved.

Open core requirements: supervision.

- Tumour segmentation (derived): RIDER repeat CT → Gross tumour delineations

## Chest CT screening

Thoracic Ct · partial · [1](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumour segmentation | Gross tumour delineations | Unknown |

- [derived_from](r-d0aef039628b45b7.md) — Tumour contours for a subset of repeat examinations [Source](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
