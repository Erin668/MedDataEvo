# [ATLAS2023](../dataset-cards/r-b8e8cadb8d798d95.md) [↗](https://atlas-challenge.u-bourgogne.fr/dataset)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-b8e8cadb8d798d95 | inferred |
| Dataset family id | f-62f4b207c7eebbe5 | inferred |
| Release year | 2023 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Liver | reported |
| Organ | Liver | inferred |
| Reported condition | Hepatocellular carcinoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 90 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Liver MRI | verified_present |
| Output structure | Liver and tumour masks | verified_present |
| Sample representation | Liver MRI + Liver and tumour masks | verified_present |
| Annotation type | Liver and tumour masks | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Registration required | verified_present |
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

[ATLAS2023 study or documentation](https://atlas-challenge.u-bourgogne.fr/dataset) — Labelled training set from the ATLAS challenge.

[ATLAS2023 — Organiser calendar dates training cases to 21 April.](https://atlas-challenge.u-bourgogne.fr/) — Organiser calendar dates training cases to 21 April.

- [src-9630ec1d4335f886](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L14802)
- [src-1ce5ca61f538781f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1264)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [ATLAS2023](https://atlas-challenge.u-bourgogne.fr/dataset).

## Global screening

MRI · field evidence. Labelled training set from the ATLAS challenge. [Methods](../docs/phase2_verification.md)

- [Training](https://atlas-challenge.u-bourgogne.fr/dataset) — 60 patients

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2023.

All three primary criteria met.

- Segmentation (direct): Liver MRI → Liver and tumour masks

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
