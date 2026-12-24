# [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) [↗](https://www.imageclef.org/2016/medical)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-7f07cbbfb3b510e5 | inferred |
| Dataset family id | f-40a1f05db0fc2564 | inferred |
| Release year | 2016 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Skin, Cell, Breast | reported |
| Organ | Unknown | unknown |
| Reported condition | Head | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Multi | reported |
| Reported scale | 31k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Biomedical figure or subfigure | verified_present |
| Output structure | Compound status, modality labels, panels or caption | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Figure status, Modality tags, Panel locations, Caption | verified_present |
| Annotation granularity | Figure and subfigure | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Compound figure detection, Multi-label classification, Figure separation, Subfigure classification, Caption prediction | verified_present |
| Subsequent tasks | Participant evaluation of modality classification using engineered features and convolutional networks | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Historical challenge registration | verified_present |
| Licence | Unknown | unknown |
| Paper url | https://ceur-ws.org/Vol-1609/16090219.pdf | verified_present |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels, Captions and descriptions (verified_present)
- Classification and recognition, Detection and localisation, Report and caption generation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[ImageCLEF 2016 &#124; Official schedule, proceedings citation, task list and DVDM taxonomy](https://www.imageclef.org/2016/medical) — Official schedule, proceedings citation, task list and DVDM taxonomy. Edition-level tasks are not all dermatology-specific.

[ImageCLEF 2016 &#124; Section 2](https://ceur-ws.org/Vol-1609/16090219.pdf) — Section 2.2 reports reuse of the 2015 training and test material and task-specific denominators. No count below is skin-specific.

[ImageCLEF 2016 &#124; Participant evaluation of modality classification using engineered features and convolutional networks](https://ceur-ws.org/Vol-1609/16090304.pdf) — Participant evaluation of modality classification using engineered features and convolutional networks

- [src-49d3670f14b83812](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L194)
- [src-d70279f6b1ef5bb7](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L882)
- [src-55f596b016ebf156](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L2786)
- [src-739911e77da57048](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4114)
- [src-c132e2c7e4131393](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5634)
- [src-7e9b74f50b84d839](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L163)
- [src-cde31d950a6dc632](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L245)
- [src-6df05a2b2e411f17](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L403)
- [src-bcfcac24ff7dfb1b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L499)
- [src-77848824d0e96b4c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L607)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Caption prediction · Alternative inputs or conditional labels · release task · skin-da00161158eeb927
- Compound figure detection · Alternative inputs or conditional labels · release task · skin-da00161158eeb927
- Figure separation · Alternative inputs or conditional labels · release task · skin-da00161158eeb927
- Multi-label classification · Alternative inputs or conditional labels · release task · skin-da00161158eeb927
- Subfigure classification · Alternative inputs or conditional labels · release task · skin-da00161158eeb927

## Global screening

Ultrasound · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, sample_representation or complete task bindings.

- Caption prediction (unknown): Alternative inputs or conditional labels

- Compound figure detection (unknown): Alternative inputs or conditional labels

- Figure separation (unknown): Alternative inputs or conditional labels

- Multi-label classification (unknown): Alternative inputs or conditional labels

- Subfigure classification (unknown): Alternative inputs or conditional labels

## Dermatology review

Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2016 | [1](https://www.imageclef.org/2016/medical) |
| homepage url | https://www.imageclef.org/2016/medical | [1](https://www.imageclef.org/2016/medical) |
| original tasks | Compound figure detection, Multi-label classification, Figure separation, Subfigure classification, Caption prediction | [1](https://www.imageclef.org/2016/medical) |
| imaging modality | Mixed publication figures including dermatology | [1](https://www.imageclef.org/2016/medical) |
| input structure | Biomedical figure or subfigure | [1](https://www.imageclef.org/2016/medical) |
| output structure | Compound status, modality labels, panels or caption | [1](https://www.imageclef.org/2016/medical) |
| annotation type | Figure status, Modality tags, Panel locations, Caption | [1](https://www.imageclef.org/2016/medical) |
| annotation granularity | Figure and subfigure | [1](https://www.imageclef.org/2016/medical) |
| access type | Historical challenge registration | [1](https://www.imageclef.org/2016/medical) |
| original data source | Biomedical literature | [1](https://ceur-ws.org/Vol-1609/16090219.pdf) [2](https://www.imageclef.org/2016/medical) |
| publication year | 2016 | [1](https://www.imageclef.org/2016/medical) |
| paper url | https://ceur-ws.org/Vol-1609/16090219.pdf | [1](https://ceur-ws.org/Vol-1609/16090219.pdf) |
| subsequent tasks | Participant evaluation of modality classification using engineered features and convolutional networks | [1](https://ceur-ws.org/Vol-1609/16090304.pdf) |

- [Source](https://www.imageclef.org/2016/medical) Official schedule, proceedings citation, task list and DVDM taxonomy. Edition-level tasks are not all dermatology-specific. {"skin_class": "DVDM", "skin_images": null}

- [Source](https://ceur-ws.org/Vol-1609/16090219.pdf) Section 2.2 reports reuse of the 2015 training and test material and task-specific denominators. No count below is skin-specific. {"all_modalities_train_test": {"compound_figure_detection": &#91;21000, 3456&#93;, "figure_separation": &#91;6783, 1614&#93;, "multilabel": &#91;1568, 1083&#93;, "subfigure_classification": &#91;6776, 4166&#93;, "caption_prediction": &#91;10000, 10000&#93;}}

## Chest CT screening

Review Queue · unresolved · Source not established

Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Mixed · unresolved · [1](https://www.imageclef.org/2016/medical)

Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark.


[Methods and open questions](../docs/pathology_verification_report.md)

## Ophthalmology screening

Unresolved · [1](https://www.imageclef.org/2016/medical)

ImageCLEF medical task catalogue does not establish an isolated ophthalmic subset.


[Methods and open questions](../docs/ophthalmology_verification_report.md)
