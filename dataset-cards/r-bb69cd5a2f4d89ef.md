# [ICIAR 2018 (WSI)](../dataset-cards/r-bb69cd5a2f4d89ef.md) [↗](https://iciar2018-challenge.grand-challenge.org/Dataset/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-bb69cd5a2f4d89ef | inferred |
| Dataset family id | f-82547e2419b8e74f | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | NA | reported |
| Organ | Unknown | unknown |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Microscopy, WSI | reported |
| Reported scale | 400 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 30 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-slide image | verified_present |
| Output structure | region contours | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | region contours | verified_present |
| Annotation granularity | Contour | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Breast tissue localization | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Request through organizer | verified_present |
| Licence | CC BY-NC-ND | verified_present |
| Paper url | https://doi.org/10.1016/j.media.2019.05.010 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[ICIAR 2018 (WSI) — iciar2018-challenge.grand-challenge.org](https://iciar2018-challenge.grand-challenge.org/Dataset/) — BACH slide track.

[BACH: Grand challenge on breast cancer histology images](https://doi.org/10.1016/j.media.2019.05.010) — Crossref published date of the associated paper. Separate from archive publication.

[BACH challenge paper](https://www.sciencedirect.com/science/article/pii/S1361841518307941) — 30 slides in the whole-slide track, separate from 400 fields.

[ICIAR 2018 (WSI) — iciar2018-challenge.grand-challenge.org](https://iciar2018-challenge.grand-challenge.org/Dataset/) — Two medical experts delineated tissue regions as closed coordinate lists.

[ICIAR 2018 (WSI) — iciar2018-challenge.grand-challenge.org](https://iciar2018-challenge.grand-challenge.org/Dataset/) — Public project or dataset documentation.

- [src-0f918ce3c5af6823](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6930)
- [src-ad71bfbe2f73d6b1](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L714)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Breast tissue localization · Whole-slide image + region contours · 30 whole slides · ev-e2074632219983da

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Breast tissue localization (derived): Whole-slide image → region contours

## Pathology screening

Pathology · partial · [1](https://iciar2018-challenge.grand-challenge.org/Dataset/) [2](https://doi.org/10.1016/j.media.2019.05.010) [3](https://www.sciencedirect.com/science/article/pii/S1361841518307941)

BACH slide track.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Breast tissue localization | region contours | 30 whole slides |

- [related view](r-d916067d97d9f684.md) — BACH track or repeated listing. Patient intersection unknown. [Source](https://iciar2018-challenge.grand-challenge.org/Dataset/)

[Methods and open questions](../docs/pathology_verification_report.md)
