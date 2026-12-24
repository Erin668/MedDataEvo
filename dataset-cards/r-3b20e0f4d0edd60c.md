# [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) [↗](https://www.cancerimagingarchive.net/collection/cptac-cm/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-3b20e0f4d0edd60c | inferred |
| Dataset family id | f-6ab01691af317135 | inferred |
| Release year | 2018 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Oncology, Radiology, Pathology | verified_present |
| Reported anatomy | Skin | reported |
| Organ | Skin | inferred |
| Reported condition | Cutaneous Melanoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/ MR/ PT | reported |
| Reported scale | 95 | reported |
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
| Reported task | Cls/ Seg | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Disease-free survival modelling from a 43-patient histology subset | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public TCIA downloads for listed v12 components | verified_present |
| Licence | CC BY 4.0 for listed v12 images | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Classification and recognition, Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[CPTAC-CM &#124; TCIA lists melanoma radiology and histology](https://www.cancerimagingarchive.net/collection/cptac-cm/) — TCIA lists melanoma radiology and histology. Imaging is not confined to skin. The data citation and update dates have different meanings.

[CPTAC-CM &#124; The version history gives the initial collection date](https://www.cancerimagingarchive.net/collection/cptac-cm/) — The version history gives the initial collection date. Current counts belong to version 12 only.

[CPTAC-CM &#124; Disease-free survival modelling from a 43-patient histology subset](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701687/) — Disease-free survival modelling from a 43-patient histology subset

[CPTAC-CM - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — CPTAC-CM archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-de5c5f9c102067a2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9442)
- [src-a221713fc20faad9](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L916)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

Identity evidence: [CPTAC-CM](https://www.cancerimagingarchive.net/collection/cptac-cm/).

## Global screening

CT and X-ray · field evidence. CPTAC-CM archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [CPTAC-CM archive total](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 182 Human subjects

- [Radiological Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 24 studies

- [Radiological Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 264 series

- [Radiological Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 52,368 images

- [Radiological Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 18 subjects

- [Tissue Slide Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 777 images

- [Tissue Slide Images (component)](https://www.cancerimagingarchive.net/collection/cptac-cm/) — 182 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Dermatology review

Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2018 | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| access type | Public TCIA downloads for listed v12 components | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| medical specialty | Oncology, Radiology, Pathology | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| disease | Cutaneous melanoma | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| imaging modality | CT, MRI, PET, Histopathology (whole-slide) | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| anatomical region | Skin | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| homepage url | https://www.cancerimagingarchive.net/collection/cptac-cm/ | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| input structure | Clinical radiology and whole-slide pathology collections | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| licence | CC BY 4.0 for listed v12 images | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) |
| subsequent tasks | Disease-free survival modelling from a 43-patient histology subset | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701687/) |

- [Source](https://www.cancerimagingarchive.net/collection/cptac-cm/) TCIA lists melanoma radiology and histology. Imaging is not confined to skin. The data citation and update dates have different meanings. {"data_citation_year": 2018, "version_checked": 12, "collection_subjects": 182, "slide_images": 777, "public_radiology_instances": 52368, "controlled_radiology_instances": null, "updated": "2026-10-21"}

## Chest CT screening

Review Queue · unresolved · Source not established

Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Excluded · Source not established

No specific brain MRI component established in the imported indication.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Review Queue · unresolved · Source not established

Abdominal CT series coverage, edition or primary evidence pending. See the original record.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701687/)

Previous field evidence retained.

[First pathology download row](https://www.cancerimagingarchive.net/collection/cptac-cm/) — subjects 182, images 777, licence CC BY 4.0, access Public


[Methods and open questions](../docs/pathology_verification_report.md)
