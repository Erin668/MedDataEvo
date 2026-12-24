# [PROMISE09](../dataset-cards/r-80db79fc9a5cabbb.md) [↗](https://www.na-mic.org/wiki/2009_prostate_segmentation_challenge_MICCAI)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-80db79fc9a5cabbb | inferred |
| Dataset family id | f-11fe7443ec5f8c8e | inferred |
| Release year | 2009 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Prostate | reported |
| Organ | Prostate | inferred |
| Reported condition | Prostate cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 15 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Prostate MRI | verified_present |
| Output structure | Prostate contour | verified_present |
| Sample representation | Prostate MRI + Prostate contour | verified_present |
| Annotation type | Prostate contour | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[PROMISE09 study or documentation](https://www.na-mic.org/wiki/2009_prostate_segmentation_challenge_MICCAI) — MRI-guided prostate therapy segmentation evaluation.

[PROMISE09 — Official training availability calendar: June 2009.](https://www.na-mic.org/wiki/2009_prostate_segmentation_challenge_MICCAI) — Official training availability calendar: June 2009.

- [src-fd21b4d177c628ac](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12114)
- [src-10dcbef6d6ea1873](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L14386)
- [src-ae5776529382a697](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1096)
- [src-f822c920cd065d5c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1238)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [PROMISE09](https://www.na-mic.org/wiki/2009_prostate_segmentation_challenge_MICCAI).

## Global screening

MRI · field evidence. MRI-guided prostate therapy segmentation evaluation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2009.

All three primary criteria met.

- Segmentation (direct): Prostate MRI → Prostate contour

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
