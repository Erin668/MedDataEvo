# [MSD02 Heart](../dataset-cards/r-ab0d8f8dae8c4484.md) [↗](http://medicaldecathlon.com/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ab0d8f8dae8c4484 | inferred |
| Dataset family id | f-3614d4593a6417f1 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Heart | reported |
| Organ | Heart | inferred |
| Reported condition | Cardiac conditions | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 30 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | 30 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Single-phase cardiac MR volume | verified_present |
| Output structure | Left atrial mask | verified_present |
| Sample representation | Single-phase cardiac MR volume + Left atrial mask | verified_present |
| Annotation type | Left atrial mask | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | https://arxiv.org/pdf/2106.05735 | verified_present |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[MSD02 Heart study or documentation](https://arxiv.org/pdf/2106.05735) — Decathlon heart data originated in LASC 2013.

- [src-cc965af9c7e553be](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12818)
- [src-0db013444eec9a50](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1140)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [MSD02 Heart](https://arxiv.org/pdf/2106.05735).

## Global screening

MRI · field evidence. Decathlon heart data originated in LASC 2013. [Methods](../docs/phase2_verification.md)

- [Training](https://arxiv.org/pdf/2106.05735) — 20 volumes

- [Test](https://arxiv.org/pdf/2106.05735) — 10 volumes

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Segmentation (direct): Single-phase cardiac MR volume → Left atrial mask

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
