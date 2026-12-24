# [TCGA-KIRC](../dataset-cards/r-ab0a4dfc81ddce1b.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-kirc/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ab0a4dfc81ddce1b | inferred |
| Dataset family id | f-0b0a787ca9cb1d28 | inferred |
| Release year | 2014 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Kidney | reported |
| Organ | Kidney | inferred |
| Reported condition | Kidney cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CR/CT/MR | reported |
| Reported scale | 2654 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 192581 | verified_present |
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
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[TCGA-KIRC - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — TCGA-KIRC archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-e6732b376fc57c52](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9202)
- [src-6db63b86b332ce8a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L901)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: scale.

Identity evidence: [TCGA-KIRC](https://www.cancerimagingarchive.net/collection/tcga-kirc/).

## Global screening

CT and X-ray · field evidence. TCGA-KIRC archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [TCGA-KIRC archive total](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — 267 Human subjects

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — 439 studies

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — 2,654 series

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — 192,581 images

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — 267 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: input_structure, original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Mixed Collection · component_only · [1](https://www.cancerimagingarchive.net/collection/tcga-kirc/)

Archive lists CT and this location. Joint series coverage and subject counts remain unresolved.

[Kidney](https://www.cancerimagingarchive.net/collection/tcga-kirc/) — modality CT


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Linked Cohort · unresolved · [1](https://www.cancerimagingarchive.net/collection/tcga-kirc/)

TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue.


[Methods and open questions](../docs/pathology_verification_report.md)
