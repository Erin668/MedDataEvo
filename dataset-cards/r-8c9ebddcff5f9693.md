# [CMB-MEL](../dataset-cards/r-8c9ebddcff5f9693.md) [↗](https://www.cancerimagingarchive.net/collection/cmb-mel/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-8c9ebddcff5f9693 | inferred |
| Dataset family id | f-6948ff4dc493c846 | inferred |
| Release year | 2022 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Oncology, Radiology, Pathology | verified_present |
| Reported anatomy | Skin | reported |
| Organ | Skin | inferred |
| Reported condition | Melanoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US/ CT/ PET/ WSI | reported |
| Reported scale | 40 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Clinical radiology and whole-slide pathology collections | verified_present |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | False | reported |
| Reported task | Cls | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public and controlled components | verified_present |
| Licence | CC BY 4.0 for public components; controlled head imaging excluded | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared name; Shared url; The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[CMB-MEL &#124; TCIA lists melanoma radiology and histology](https://www.cancerimagingarchive.net/collection/cmb-mel/) — TCIA lists melanoma radiology and histology. Imaging is not confined to skin. The data citation and update dates have different meanings.

[CMB-MEL &#124; The version history gives the initial collection date](https://www.cancerimagingarchive.net/collection/cmb-mel/) — The version history gives the initial collection date. Current counts belong to version 12 only.

- [src-92bcbf2b739ae111](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16610)
- [src-40bdaaf3c0e02757](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1403)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

Ultrasound · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Dermatology review

Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2022 | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| imaging modality | CT, MRI, PET, Histopathology (whole-slide), Ultrasound | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| medical specialty | Oncology, Radiology, Pathology | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| disease | Melanoma | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| anatomical region | Various | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| homepage url | https://www.cancerimagingarchive.net/collection/cmb-mel/ | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| input structure | Clinical radiology and whole-slide pathology collections | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| access type | Public and controlled components | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| licence | CC BY 4.0 for public components; controlled head imaging excluded | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |

- [Source](https://www.cancerimagingarchive.net/collection/cmb-mel/) TCIA lists melanoma radiology and histology. Imaging is not confined to skin. The data citation and update dates have different meanings. {"data_citation_year": 2022, "version_checked": 12, "collection_subjects": 66, "slide_images": 143, "public_radiology_instances": 75459, "controlled_radiology_instances": 127708, "updated": "2026-07-02"}

## Pathology screening

Pathology · partial · [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)

Previous field evidence retained.

[First pathology download row](https://www.cancerimagingarchive.net/collection/cmb-mel/) — subjects 61, images 143, licence CC BY 4.0, access Public


[Methods and open questions](../docs/pathology_verification_report.md)
