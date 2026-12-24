# [TDSC-ABUS2023](../dataset-cards/r-825eefe3c2cf6d50.md) [↗](https://tdsc-abus2023.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-825eefe3c2cf6d50 | inferred |
| Dataset family id | f-e597bb93bdc480e6 | inferred |
| Release year | 2023 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Breast cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US | reported |
| Reported scale | 200 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | 200 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | 3D automated breast ultrasound | verified_present |
| Output structure | Tumour location, mask and class | verified_present |
| Sample representation | 3D automated breast ultrasound + Tumour location, mask and class | verified_present |
| Annotation type | Tumour location, mask and class | verified_present |
| Annotation granularity | Lesion and voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg/ Cls/ Det | reported |
| Original tasks | Detection, Segmentation, Classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://arxiv.org/abs/2501.15588 | verified_present |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels, Pixel-level or voxel-level masks (verified_present)
- Detection and localisation, Segmentation, Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Tdsc-Abus2023 - TDSC-ABUS2023 - Grand Challenge](https://tdsc-abus2023.grand-challenge.org/) — Official schedule records a 2023 training release.

[TDSC-ABUS2023 study or documentation](https://arxiv.org/abs/2501.15588) — Challenge report appeared as a preprint after the challenge.

[Tdsc-Abus2023 - TDSC-ABUS2023 - Grand Challenge](https://tdsc-abus2023.grand-challenge.org/) — Training, closed test and open validation volumes.

[TDSC-ABUS2023 — Separate tumour classification and voxel segmentation targets.](https://tdsc-abus2023.grand-challenge.org/) — Separate tumour classification and voxel segmentation targets.

- [src-6cd96c3e0a89d768](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16418)
- [src-ee99d1fcfd1e9954](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1391)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective, scale.

Identity evidence: [TDSC-ABUS2023](https://tdsc-abus2023.grand-challenge.org/).

## Global screening

Ultrasound · field evidence. Training, closed test and open validation volumes. [Methods](../docs/phase2_verification.md)

- [Training](https://tdsc-abus2023.grand-challenge.org/) — 100 volumes

- [Closed test](https://tdsc-abus2023.grand-challenge.org/) — 70 volumes

- [Open validation](https://tdsc-abus2023.grand-challenge.org/) — 30 volumes

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: unresolved.

All three primary criteria met.

- Classification (derived): 3D automated breast ultrasound → Tumour class

- Detection (derived): 3D automated breast ultrasound → Tumour location

- Segmentation (derived): 3D automated breast ultrasound → Tumour mask
