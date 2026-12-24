# [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-1bee3311faaca48b | inferred |
| Dataset family id | f-20432ca2ec353eb6 | inferred |
| Release year | 2017 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Thorax diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 112.1k | reported |
| Number of patients | 30805 | verified_present |
| Number of images | 112120 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Frontal radiograph | verified_present |
| Output structure | Report-mined disease indicators | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Report-mined disease indicators | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Multi-label classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [ChestX-Det](../dataset-cards/r-259bd33b08cabbe0.md) [↗](https://opendatalab.com/OpenDataLab/ChestX-Det) | reannotated_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [3578 images with expert boxes and polygons.](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — 3578 images with expert boxes and polygons. |
| [ChestMNIST v1](../dataset-cards/r-14331ba64490f49a.md) [↗](https://medmnist.com/v1) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [28 by 28 images and inherited labels.](https://arxiv.org/pdf/2010.14925) — 28 by 28 images and inherited labels. |
| [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) [↗](https://data.mendeley.com/datasets/jctsfj2sfn/1) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [NIH collection named in the source list.](https://data.mendeley.com/datasets/jctsfj2sfn/1) — NIH collection named in the source list. |
| [NODE21](../dataset-cards/r-6f7cb3a02d8ac530.md) [↗](https://node21.grand-challenge.org/) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [Contributes to the pooled NODE21 training data.](https://node21.grand-challenge.org/Data/) — Contributes to the pooled NODE21 training data. |
| [RANZCR CLiP](../dataset-cards/r-4495369308418dbc.md) [↗](https://www.kaggle.com/competitions/ranzcr-clip-catheter-line-classification/data) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [Catheter annotations on NIH radiographs.](https://www.nature.com/articles/s41597-021-01066-8) — Catheter annotations on NIH radiographs. |
| [NIH four-finding adjudication](../dataset-cards/r-2794ded36d36ff0e.md) [↗](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [Four-finding reference adjudication.](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) — Four-finding reference adjudication. |

## Evidence

Latest verified release field: 2026-12-23

[NIH Chest X-ray 14 — www.kaggle.com](https://www.kaggle.com/nih-chest-xrays/data) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Frontal radiograph, output structure = Report-mined disease indicators, annotation type = &#91;'Report-mined disease indicators'&#93;, annotation granularity = Image, original tasks = &#91;'Multi-label classification'&#93;, number of images = 112120, number of patients = 30805

[NIH Chest X-ray 14 — www.nature.com](https://www.nature.com/articles/s41597-021-01066-8) — Documented release year = 2017

- [src-393fb62d187c2611](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1266)
- [src-4a28318c60fa1d72](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L282)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Multi-label classification · Frontal radiograph + Report-mined disease indicators · release task · ev-be3ab4e5e9d48d3d

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, supervision, target_capabilities.

- Multi-label classification (derived): Frontal radiograph → Report-mined disease indicators

## Chest X-ray screening

Chest Radiography · partial · [1](https://www.kaggle.com/nih-chest-xrays/data) [2](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [3](https://arxiv.org/pdf/2010.14925) [4](https://data.mendeley.com/datasets/jctsfj2sfn/1) [5](https://node21.grand-challenge.org/Data/) [6](https://arxiv.org/pdf/2010.03975) [7](https://arxiv.org/abs/1711.05225) [8](https://www.nature.com/articles/s41597-021-01066-8) [9](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)

NIH distribution. Patient denominators differ from the eight-label paper.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Multi-label classification | Report-mined disease indicators | Unknown |

- [Documented use](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) — Lesion delineation
- [Documented use](https://arxiv.org/pdf/2010.14925) — Compact classification benchmark
- [Documented use](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Three-class classification
- [Documented use](https://node21.grand-challenge.org/Data/) — Nodule detection and generation
- [Documented use](https://arxiv.org/abs/1711.05225) — CheXNet pneumonia detection
- [Documented use](https://www.nature.com/articles/s41597-021-01066-8) — Device position assessment
- [Documented use](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) — Reference standard evaluation
- [related view](r-d9c2f9cd69d954d7.md) — A later study describes an update. Patient totals differ. Subset status unproven. [Source](https://arxiv.org/pdf/2010.03975)

[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
