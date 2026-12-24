# [AutoPET](../dataset-cards/r-a3cacf203dc6d7b9.md) [↗](https://autopet.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a3cacf203dc6d7b9 | inferred |
| Dataset family id | f-5f743ac75f64b0cd | inferred |
| Release year | 2022 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Whole-body | reported |
| Organ | Unknown | unknown |
| Reported condition | Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/PET | reported |
| Reported scale | 1014 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-body FDG PET/CT | verified_present |
| Output structure | Tumour lesion masks | verified_present |
| Sample representation | Whole-body FDG PET/CT + Tumour lesion masks | verified_present |
| Annotation type | Tumour lesion masks | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Description - autoPET - Grand Challenge](https://autopet.grand-challenge.org/) — Single-site training population. The same count recurs in both editions and both modality views.

[AutoPET — First autoPET organizer training release calendar.](https://autopet.grand-challenge.org/Timeline/) — First autoPET organizer training release calendar.

- [src-278657bc81be1dff](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7522)
- [src-976c5ed6480afe0a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L796)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [AutoPET](https://autopet.grand-challenge.org/).

## Global screening

CT and X-ray · field evidence. Single-site training population. The same count recurs in both editions and both modality views. [Methods](../docs/phase2_verification.md)

- [Training](https://autopet.grand-challenge.org/) — 1,014 studies

- [Training](https://autopet.grand-challenge.org/) — 900 patients

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2022.

All three primary criteria met.

- Segmentation (direct): Whole-body FDG PET/CT → Tumour lesion masks

## Chest CT screening

Review Queue · unresolved · Source not established

Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Review Queue · unresolved · Source not established

Abdominal CT series coverage, edition or primary evidence pending. See the original record.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
