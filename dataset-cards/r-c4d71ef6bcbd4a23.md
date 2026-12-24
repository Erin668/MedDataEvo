# [PSFHS](../dataset-cards/r-c4d71ef6bcbd4a23.md) [↗](https://ps-fh-aop-2023.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c4d71ef6bcbd4a23 | inferred |
| Dataset family id | f-0d3d120215a349e9 | inferred |
| Release year | 2023 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | NA | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US | reported |
| Reported scale | 4.7k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Intrapartum ultrasound | verified_present |
| Output structure | Pubic symphysis and fetal head masks | verified_present |
| Sample representation | Intrapartum ultrasound + Pubic symphysis and fetal head masks | verified_present |
| Annotation type | Pubic symphysis and fetal head masks | verified_present |
| Annotation granularity | Pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://arxiv.org/abs/2409.10980 | verified_present |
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

[Ps-Fh-Aop-2023 - FH-PS-AOP challenge - Grand Challenge](https://ps-fh-aop-2023.grand-challenge.org/) — The site dates the release of public training examples to January 2023.

[PSFHS study or documentation](https://arxiv.org/abs/2409.10980) — Challenge report preprint.

- [src-c955899deb551022](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5682)
- [src-89b440430da4ce3f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L610)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [PSFHS](https://ps-fh-aop-2023.grand-challenge.org/).

## Global screening

Ultrasound · field evidence. Challenge report preprint. [Methods](../docs/phase2_verification.md)

- [Labelled training set](https://ps-fh-aop-2023.grand-challenge.org/) — 4,000 cases

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2023.

All three primary criteria met.

- Segmentation (direct): Intrapartum ultrasound → Pubic symphysis and fetal head masks
