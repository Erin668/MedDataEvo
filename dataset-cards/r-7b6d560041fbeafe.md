# [HNSCC-mIF-mIHC](../dataset-cards/r-7b6d560041fbeafe.md) [↗](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-7b6d560041fbeafe | inferred |
| Dataset family id | f-38ae024b836a6f5b | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Head | conflicting |
| Organ | Unknown | unknown |
| Reported condition | NA | conflicting |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | Neck | conflicting |
| Number of patients | 8 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Immunofluorescence/Immunohistochemistry image | verified_present |
| Output structure | CD3 and CD8 measurements, Registered mIF target, Tumor and immune cell labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | CD3 and CD8 measurements, Registered mIF target, Tumor and immune cell labels | verified_present |
| Annotation granularity | Cell and paired section | verified_present |
| Reported label | Unknown | unknown |
| Reported task | No | conflicting |
| Original tasks | Lymphocyte quantification, Virtual staining, Cell phenotyping | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public (pathology download) | verified_present |
| Licence | CC BY 4.0 (pathology download) | verified_present |
| Paper url | https://doi.org/10.1007/978-3-031-43987-2_68 | verified_present |
| Verification status | partial | inferred |
| Review notes | Possible column shift; Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[HNSCC-mIF-mIHC — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) — The same sections were stained twice and registered. Tissue and cell observations share patient identity.

[HNSCC-mIF-mIHC — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) — TCIA pathology file terms and date of the first numbered archive version where reported.

[An AI-Ready Multiplex Staining Dataset for Reproducible and Accurate Characterization of Tumor Immune Microenvironment](https://doi.org/10.1007/978-3-031-43987-2_68) — Crossref published date of the associated paper. Separate from archive publication.

- [src-233115a634529885](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5058)
- [src-39a8c283fced43ee](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L558)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Cell phenotyping · Alternative inputs or conditional labels · release task · ev-f01e95ee71bca288
- Lymphocyte quantification · Alternative inputs or conditional labels · release task · ev-f01e95ee71bca288
- Virtual staining · Alternative inputs or conditional labels · release task · ev-f01e95ee71bca288

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Pathology screening

Pathology · partial · [1](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) [2](https://doi.org/10.1007/978-3-031-43987-2_68)

The same sections were stained twice and registered. Tissue and cell observations share patient identity.

[First pathology download row](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) — subjects 8, images 3216, licence CC BY 4.0, access Public

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Lymphocyte quantification | CD3 and CD8 measurements | Unknown |
| Virtual staining | Registered mIF target | Unknown |
| Cell phenotyping | Tumor and immune cell labels | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
