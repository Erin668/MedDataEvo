# [ChestX-Det](../dataset-cards/r-259bd33b08cabbe0.md) [↗](https://opendatalab.com/OpenDataLab/ChestX-Det)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-259bd33b08cabbe0 | inferred |
| Dataset family id | f-528a1fc5dc0d05ff | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 3.6k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 3578 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | NIH chest radiograph | verified_present |
| Output structure | Bounding boxes/Polygons | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Bounding boxes, Polygons | verified_present |
| Annotation granularity | Lesion | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Abnormality detection, Region delineation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | 3578 images with expert boxes and polygons. | verified_present |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://arxiv.org/abs/2104.10326 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [ChestX-Det](../dataset-cards/r-259bd33b08cabbe0.md) [↗](https://opendatalab.com/OpenDataLab/ChestX-Det) | reannotated_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [3578 images with expert boxes and polygons.](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — 3578 images with expert boxes and polygons. |

## Evidence

Latest verified release field: 2026-12-23

[ChestX-Det — github.com](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = NIH chest radiograph, output structure = Bounding boxes/Polygons, annotation type = &#91;'Bounding boxes', 'Polygons'&#93;, annotation granularity = Lesion, original tasks = &#91;'Abnormality detection', 'Region delineation'&#93;, number of images = 3578

[ChestX-Det — github.com](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — Documented number of annotators = 3, original data source = NIH ChestX-ray14

[ChestX-Det — github.com](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — 3578 images with expert boxes and polygons.

[ChestX-Det — arxiv.org](https://arxiv.org/abs/2104.10326) — Documented publication year = 2021, paper url = https://arxiv.org/abs/2104.10326

- [src-ebce18a817e1461a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1666)
- [src-35a98d8b02772a4b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L307)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Abnormality detection · NIH chest radiograph + Bounding boxes · release task · ev-41cc23cd96bed18e
- Region delineation · NIH chest radiograph + Polygons · release task · ev-41cc23cd96bed18e

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Abnormality detection (derived): NIH chest radiograph → Bounding boxes

- Region delineation (derived): NIH chest radiograph → Polygons

## Chest X-ray screening

Chest Radiography · partial · [1](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [2](https://arxiv.org/abs/2104.10326)

Thirteen categories. The author source supports the dataset, not independent mirror integrity.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Abnormality detection | Bounding boxes | Unknown |
| Region delineation | Polygons | Unknown |

- [reannotated_from](r-1bee3311faaca48b.md) — 3578 images with expert boxes and polygons. [Source](https://github.com/Deepwise-AILab/ChestX-Det-Dataset)

[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
