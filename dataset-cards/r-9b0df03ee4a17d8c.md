# [Ultrasound Nerve Segmentation](../dataset-cards/r-9b0df03ee4a17d8c.md) [↗](https://www.kaggle.com/c/ultrasound-nerve-segmentation/data/?select=sample_submission.csv)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-9b0df03ee4a17d8c | inferred |
| Dataset family id | f-79206a66cd51959e | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brachial Plexus | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US | reported |
| Reported scale | 11.3k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Neck ultrasound image | verified_present |
| Output structure | Brachial plexus mask | verified_present |
| Sample representation | Neck ultrasound image + Brachial plexus mask | verified_present |
| Annotation type | Brachial plexus mask | verified_present |
| Annotation granularity | Pixel | verified_present |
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
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Ultrasound Nerve Segmentation study or documentation](https://www.kaggle.com/c/ultrasound-nerve-segmentation/data/?select=sample_submission.csv) — Kaggle challenge objective.

- [src-65e18c6697640997](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5602)
- [src-e0bb7f9d62b6ac12](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L605)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [Ultrasound Nerve Segmentation](https://www.kaggle.com/c/ultrasound-nerve-segmentation/data/?select=sample_submission.csv).

## Global screening

Ultrasound · field evidence. Kaggle challenge objective. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Segmentation (direct): Neck ultrasound image → Brachial plexus mask
