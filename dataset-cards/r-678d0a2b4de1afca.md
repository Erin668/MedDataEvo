# [HC18](../dataset-cards/r-678d0a2b4de1afca.md) [↗](https://hc18.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-678d0a2b4de1afca | inferred |
| Dataset family id | f-43faaa7926ff3c63 | inferred |
| Release year | 2018 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Skull | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | US | reported |
| Reported scale | 1.3k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | 2D fetal ultrasound and pixel size | verified_present |
| Output structure | Head circumference | verified_present |
| Sample representation | 2D fetal ultrasound and pixel size + Head circumference | verified_present |
| Annotation type | Head circumference | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Meas | reported |
| Original tasks | Head circumference measurement | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Open | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[HC18 study or documentation](https://zenodo.org/records/1327317) — Zenodo version 2 includes pixel size and head circumference in a training CSV.

[HC18 study or documentation](https://hc18.grand-challenge.org/) — Challenge page specifies the head circumference measurement plane.

- [src-e2cc74fef8f159fe](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5442)
- [src-4550497229844c93](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L595)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation.

Identity evidence: [HC18](https://zenodo.org/records/1327317).

## Global screening

Ultrasound · field evidence. Challenge page specifies the head circumference measurement plane. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 100. First documented availability: unresolved.

Open core requirements: supervision, target_capabilities.

- Head circumference measurement (direct): 2D fetal ultrasound and pixel size → Head circumference
