# [SN-AM](../dataset-cards/r-b8cb4ba17b9bfab1.md) [↗](https://www.cancerimagingarchive.net/collection/sn-am/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-b8cb4ba17b9bfab1 | inferred |
| Dataset family id | f-752651fdde9cba14 | inferred |
| Release year | 2019 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Lymph Node | reported |
| Organ | Unknown | unknown |
| Reported condition | Melanoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 190 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 190 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Microscopy image | verified_present |
| Output structure | reference appearance | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | reference appearance | verified_present |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Stain normalization | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public (pathology download) | verified_present |
| Licence | CC BY 3.0 (pathology download) | verified_present |
| Paper url | https://doi.org/10.1016/j.media.2020.101788 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[SN-AM — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/sn-am/) — 90 B-ALL and 100 multiple myeloma images. The archive has a mismatch between study and subject counts.

[SN-AM — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/sn-am/) — TCIA pathology file terms and date of the first numbered archive version where reported.

[GCTI-SN: Geometry-inspired chemical and tissue invariant stain normalization of microscopic medical images](https://doi.org/10.1016/j.media.2020.101788) — Crossref published date of the associated paper. Separate from archive publication.

[SN-AM — Stain appearance reference, not a diagnostic label.](https://www.cancerimagingarchive.net/collection/sn-am/) — Stain appearance reference, not a diagnostic label.

- [src-af2504f7da995f47](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5074)
- [src-92fdc33873b7d134](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L559)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, scale.

Identity evidence: [SN-AM](https://www.cancerimagingarchive.net/collection/sn-am/).

- Stain normalization · Microscopy image + reference appearance · release task · ev-2552b7e5c3e45655

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 100. First documented availability: unresolved.

Open core requirements: supervision, target_capabilities.

- Stain normalization (derived): Microscopy image → reference appearance

## Pathology screening

Pathology · partial · [1](https://www.cancerimagingarchive.net/collection/sn-am/) [2](https://doi.org/10.1016/j.media.2020.101788)

90 B-ALL and 100 multiple myeloma images. The archive has a mismatch between study and subject counts.

[First pathology download row](https://www.cancerimagingarchive.net/collection/sn-am/) — subjects 16, images 190, licence CC BY 3.0, access Public, caveat Slide download lists 16 subjects and 60 studies. Collection header lists 60 subjects.

| Reported subset | Unit | Count |
|---|---|---|
| B-ALL | images | 90 |
| Multiple myeloma | images | 100 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Stain normalization | reference appearance | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
