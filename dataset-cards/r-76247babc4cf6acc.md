# [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-76247babc4cf6acc | inferred |
| Dataset family id | f-bf5da8a8751360a7 | inferred |
| Release year | 2015 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Chest | reported |
| Organ | Unknown | unknown |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 31 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Clinical and phantom CT | verified_present |
| Output structure | Repeated DICOM segmentations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Repeated DICOM segmentations | verified_present |
| Annotation granularity | Tumour and algorithm | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation reproducibility | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | QIN lung input to the segmentation comparison | verified_present |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | derived_from | [RIDER Lung CT](../dataset-cards/r-d0aef039628b45b7.md) [↗](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) | [RIDER input to the multi-source experiment](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — RIDER input to the multi-source experiment |
| [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | derived_from | [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) [↗](https://www.cancerimagingarchive.net/collection/lidc-idri/) | [LIDC input to the multi-source experiment](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — LIDC input to the multi-source experiment |
| [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | derived_from | [QIN LUNG CT](../dataset-cards/r-84e03e3e77f3bd17.md) [↗](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) | [QIN lung input to the segmentation comparison](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — QIN lung input to the segmentation comparison |
| [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) [↗](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) | derived_from | [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | [Ten patient scans used in the QIN experiment](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten patient scans used in the QIN experiment |

## Evidence

Latest verified release field: 2026-12-24

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT', 'Phantom CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Clinical and phantom CT, output structure = Repeated DICOM segmentations, annotation type = &#91;'Repeated DICOM segmentations'&#93;, annotation granularity = Tumour and algorithm, original tasks = &#91;'Segmentation reproducibility'&#93;, disease = &#91;'Non-small cell lung cancer'&#93;

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — Documented release year = 2015, licence = CC BY 3.0

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — RIDER input to the multi-source experiment

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — LIDC input to the multi-source experiment

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — QIN lung input to the segmentation comparison

[QIN-LungCT-Seg — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — Documented original data source = LIDC, RIDER, Stanford, Moffitt and phantom inputs

[QIN-LUNGCT-SEG - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — QIN-LUNGCT-SEG archive. Human, Physical Phantom. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-28c6687ce1b3560b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9826)
- [src-8ef4b15043fe8e1b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L940)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, reuse.

Identity evidence: [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/).

- Segmentation reproducibility · Clinical and phantom CT + Repeated DICOM segmentations · release task · ev-61253de2ddf731f2

## Global screening

CT and X-ray · field evidence. QIN-LUNGCT-SEG archive. Human, Physical Phantom. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [QIN-LUNGCT-SEG archive total](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 31 Human, Physical Phantom entries

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 31 studies

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 378 series

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 378 images

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 31 subjects

- [CT Images & Segmentations Combined (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 31 studies

- [CT Images & Segmentations Combined (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 409 series

- [CT Images & Segmentations Combined (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 7,192 images

- [CT Images & Segmentations Combined (component)](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) — 31 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 100. First documented availability: unresolved.

Open core requirements: supervision, target_capabilities.

- Segmentation reproducibility (derived): Clinical and phantom CT → Repeated DICOM segmentations

## Chest CT screening

Specialized Ct · partial · [1](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) [2](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)

Version 3 excludes the Stanford subset. Human and phantom inputs must be separated.

| Reported subset | Unit | Count |
|---|---|---|
| Original experiment | scans | 41 |
| Tumour volumes | volumes | 52 |
| Original nine per volume | segmentations | 468 |
| Version 3 SEG table | objects | 378 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation reproducibility | Repeated DICOM segmentations | Unknown |

- [Documented use](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten patient scans used in the QIN experiment
- [derived_from](r-d0aef039628b45b7.md) — RIDER input to the multi-source experiment [Source](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/)
- [derived_from](r-8a5741c21124e3ac.md) — LIDC input to the multi-source experiment [Source](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/)
- [derived_from](r-84e03e3e77f3bd17.md) — QIN lung input to the segmentation comparison [Source](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
