# [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) [↗](https://medmnist.com/v1)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-840eaf05fefececd | inferred |
| Dataset family id | f-ae466a8e7c8150bb | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Retina, Breast, Lung | reported |
| Organ | Unknown | unknown |
| Reported condition | Multi-disease | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Multi | reported |
| Reported scale | 100k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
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
| Original tasks | Medical image classification | verified_present |
| Subsequent tasks | DermaMNIST split leakage and duplicate analysis | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; The imported MedMNIST records describe the same benchmark in several categories. Never sum these rows.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[MedMNIST &#124; The v1 benchmark documents multiclass classification of the DermaMNIST component](https://medmnist.com/v1) — The v1 benchmark documents multiclass classification of the DermaMNIST component.

[MedMNIST &#124; DermaMNIST split leakage and duplicate analysis](https://www.nature.com/articles/s41597-025-04382-5) — DermaMNIST split leakage and duplicate analysis

[MedMNIST &#124; The v1](https://zenodo.org/records/4269852) — The v1.0 deposit was published on 12 November 2020.

- [src-b189521463ee84f7](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L850)
- [src-3eca223e22770ccb](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L3906)
- [src-a3e7d3584c0d7426](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L243)
- [src-8ce20a424bae3e3e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L486)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

- Medical image classification (unknown): No unique binding

## Dermatology review

DermaMNIST component of MedMNIST v1 only. Other components are outside the scope. The imported MedMNIST records describe the same benchmark in several categories. Never sum these rows.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2020 | [1](https://zenodo.org/records/4269852) |
| homepage url | https://medmnist.com/v1 | [1](https://medmnist.com/v1) |
| original tasks | Medical image classification | [1](https://medmnist.com/v1) |
| publication year | 2021 | [1](https://medmnist.com/v1) |
| subsequent tasks | DermaMNIST split leakage and duplicate analysis | [1](https://www.nature.com/articles/s41597-025-04382-5) |

- [Source](https://medmnist.com/v1) Official subset table and proceedings citation. The licence follows the source dataset. {"publication_year": 2021, "training_images": 7007, "validation_images": 1003, "test_images": 2005, "component": "DermaMNIST", "licence_rule": "Source terms apply to each component"}

- [Source](https://arxiv.org/pdf/2010.14925) The paper identifies HAM10000 and the seven-class resizing protocol. {"source": "HAM10000", "images": 10015, "imaging_modality": "Dermoscopy", "annotation_granularity": "Image", "annotation_type": "Diagnostic category", "sample_representation": "28 by 28 RGB dermoscopic image + One of seven labels", "preprint_year": 2020}

## Chest X-ray screening

Mixed Collection · component_only · [1](https://medmnist.com/v1)

ChestMNIST and PneumoniaMNIST are distinct components. No parent totals transferred.

[MedMNIST v1](https://medmnist.com/v1) — chestmnist_images 112120, pneumoniamnist_images 5856


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Mixed Collection · component_only · [1](https://www.nature.com/articles/s41597-022-01721-8)

LIDC crops, binary malignancy rating groups. The imported task or edition may differ.

[NoduleMNIST3D in MedMNIST v2](https://www.nature.com/articles/s41597-022-01721-8) — modality Chest CT


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Mixed · unresolved · [1](https://medmnist.com/v1)

PathMNIST subset only. Nine tissue classes with 89996 training, 10004 validation and 7180 test images. No benchmark-wide pathology total.

Reference only, pending identity review

| Objective | Annotation | Sample scope |
|---|---|---|
| Tissue classification | Nine classes | PathMNIST v1 |


[Methods and open questions](../docs/pathology_verification_report.md)

## Ophthalmology screening

Mixed · unresolved · [1](https://medmnist.com/v1)

MedMNIST v1 eye subsets only.

Reference only, pending identity review

| Objective | Annotation | Sample scope |
|---|---|---|
| OCTMNIST classification | four classes | 97477 train + 10832 validation + 1000 test |
| RetinaMNIST ordinal regression | five grades | 1080 train + 120 validation + 400 test |

- [related_view](r-5b581482ff4244e1.md) — Shared benchmark or possible mirror. Sample identity and overlap must be checked separately. [Source](https://medmnist.com/v1)

[Methods and open questions](../docs/ophthalmology_verification_report.md)
