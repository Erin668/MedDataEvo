# [ImageCLEF 2015](../dataset-cards/r-4afcef733acec7ca.md) [↗](https://www.imageclef.org/2015/medical)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-4afcef733acec7ca | inferred |
| Dataset family id | f-01961e5784b8d0e0 | inferred |
| Release year | 2015 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Skin, Cell, Breast | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Multi | reported |
| Reported scale | 0 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Biomedical figure or subfigure | verified_present |
| Output structure | Compound status, modality labels, panels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Figure status, Modality tags, Panel locations | verified_present |
| Annotation granularity | Figure and subfigure | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Compound figure detection, Multi-label classification, Figure separation, Subfigure classification | verified_present |
| Subsequent tasks | Reuse of 2015 challenge partitions in the 2016 medical benchmark | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Historical challenge registration | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition, Detection and localisation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[ImageCLEF 2015 &#124; Official schedule, proceedings citation, task list and DVDM taxonomy](https://www.imageclef.org/2015/medical) — Official schedule, proceedings citation, task list and DVDM taxonomy. Edition-level tasks are not all dermatology-specific.

[ImageCLEF 2015 &#124; Reuse of 2015 challenge partitions in the 2016 medical benchmark](https://ceur-ws.org/Vol-1609/16090219.pdf) — Reuse of 2015 challenge partitions in the 2016 medical benchmark

- [src-4c95c69bcb311910](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5506)
- [src-d794841fb74c8c7a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L599)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Compound figure detection · Alternative inputs or conditional labels · release task · skin-929d4f846a7e691d
- Figure separation · Alternative inputs or conditional labels · release task · skin-929d4f846a7e691d
- Multi-label classification · Alternative inputs or conditional labels · release task · skin-929d4f846a7e691d
- Subfigure classification · Alternative inputs or conditional labels · release task · skin-929d4f846a7e691d

## Global screening

Ultrasound · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, sample_representation or complete task bindings.

- Compound figure detection (unknown): Alternative inputs or conditional labels

- Figure separation (unknown): Alternative inputs or conditional labels

- Multi-label classification (unknown): Alternative inputs or conditional labels

- Subfigure classification (unknown): Alternative inputs or conditional labels

## Dermatology review

Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2015 | [1](https://www.imageclef.org/2015/medical) |
| homepage url | https://www.imageclef.org/2015/medical | [1](https://www.imageclef.org/2015/medical) |
| original tasks | Compound figure detection, Multi-label classification, Figure separation, Subfigure classification | [1](https://www.imageclef.org/2015/medical) |
| imaging modality | Mixed publication figures including dermatology | [1](https://www.imageclef.org/2015/medical) |
| input structure | Biomedical figure or subfigure | [1](https://www.imageclef.org/2015/medical) |
| output structure | Compound status, modality labels, panels | [1](https://www.imageclef.org/2015/medical) |
| annotation type | Figure status, Modality tags, Panel locations | [1](https://www.imageclef.org/2015/medical) |
| annotation granularity | Figure and subfigure | [1](https://www.imageclef.org/2015/medical) |
| access type | Historical challenge registration | [1](https://www.imageclef.org/2015/medical) |
| original data source | Biomedical literature | [1](https://www.imageclef.org/2015/medical) |
| publication year | 2015 | [1](https://www.imageclef.org/2015/medical) |
| subsequent tasks | Reuse of 2015 challenge partitions in the 2016 medical benchmark | [1](https://ceur-ws.org/Vol-1609/16090219.pdf) |

- [Source](https://www.imageclef.org/2015/medical) Official schedule, proceedings citation, task list and DVDM taxonomy. Edition-level tasks are not all dermatology-specific. {"skin_class": "DVDM", "skin_images": null}

## Pathology screening

Mixed · unresolved · [1](https://www.imageclef.org/2015/medical)

Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark.


[Methods and open questions](../docs/pathology_verification_report.md)
