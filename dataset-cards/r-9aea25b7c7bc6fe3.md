# [CBC (Detection)](../dataset-cards/r-9aea25b7c7bc6fe3.md) [↗](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-9aea25b7c7bc6fe3 | inferred |
| Dataset family id | f-b9228df97c13d38e | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Full Body | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Microscopy | reported |
| Reported scale | 420 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Microscopy image | verified_present |
| Output structure | bounding boxes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | bounding boxes | verified_present |
| Annotation granularity | Object | verified_present |
| Reported label | True | reported |
| Reported task | Det | reported |
| Original tasks | Blood cell detection | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Detection and localisation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[CBC (Detection) — github.com](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset) — Same CBC source as the counting entry.

- [src-b882948200779a0a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6914)
- [src-26c3f41cef2149bd](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L713)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Blood cell detection · Microscopy image + bounding boxes · release task · ev-cf0ba5404f1f4900

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Blood cell detection (derived): Microscopy image → bounding boxes

## Pathology screening

Pathology · partial · [1](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset)

README states 360 images. Its train, validation and test counts sum to 420. Archive reuse and split overlap need verification.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Blood cell detection | bounding boxes | Unknown |

- [related view](r-5f464bc1d2bd2192.md) — Same CBC annotations, different objectives. [Source](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset)

[Methods and open questions](../docs/pathology_verification_report.md)
