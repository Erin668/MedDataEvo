# [SZ-CXR](../dataset-cards/r-c5dc89cd4cb470b6.md) [↗](https://arxiv.org/pdf/1803.01199v1.pdf)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c5dc89cd4cb470b6 | inferred |
| Dataset family id | f-2c51873f0f85c733 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 566 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 662 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Shenzhen Hospital chest radiograph | verified_present |
| Output structure | TB status | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | TB status | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Tuberculosis classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-23

[SZ-CXR — arxiv.org](https://arxiv.org/pdf/1803.01199) — Documented original tasks = &#91;'Tuberculosis classification'&#93;, input structure = Shenzhen Hospital chest radiograph, output structure = TB status, annotation type = &#91;'TB status'&#93;, annotation granularity = Image, medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, number of images = 662, disease = &#91;'Tuberculosis'&#93;, original data source = Shenzhen No. 3 People's Hospital

- [src-46394cbba1f9b499](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1826)
- [src-4039a24d7668d624](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L317)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Tuberculosis classification · Shenzhen Hospital chest radiograph + TB status · release task · ev-fa4b05cdde76bca7

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Tuberculosis classification (derived): Shenzhen Hospital chest radiograph → TB status

## Chest X-ray screening

Chest Radiography · partial · [1](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf) [2](https://arxiv.org/abs/1803.01199) [3](https://arxiv.org/pdf/1803.01199)

The paper studies lung segmentation and augmentation as preprocessing. Original masks and augmented counts are not inferred.

| Reported subset | Unit | Count |
|---|---|---|
| TB present | images | 336 |
| TB absent | images | 326 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tuberculosis classification | TB status | Unknown |


[Methods and open questions](../docs/chest_xray_verification_report.md)
