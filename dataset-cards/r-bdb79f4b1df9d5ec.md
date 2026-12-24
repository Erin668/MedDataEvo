# [MyoPS++ 2024](../dataset-cards/r-bdb79f4b1df9d5ec.md) [↗](https://www.zmic.org.cn/care_2024/track4/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-bdb79f4b1df9d5ec | inferred |
| Dataset family id | f-5f60983b5c76674d | inferred |
| Release year | 2024 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Heart | reported |
| Organ | Heart | inferred |
| Reported condition | Multi-center myocardial pathology | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 200+ | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Variable combinations of LGE, T2 and bSSFP | verified_present |
| Output structure | Myocardial pathology masks | verified_present |
| Sample representation | Variable combinations of LGE, T2 and bSSFP + Myocardial pathology masks | verified_present |
| Annotation type | Myocardial pathology masks | verified_present |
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

[MyoPS++ 2024 study or documentation](https://www.zmic.org.cn/care_2024/track4/) — Seven-centre track with variable sequence availability.

[MyoPS++ 2024 — Official training availability calendar: May 10 2024.](https://www.zmic.org.cn/care_2024/track4/) — Official training availability calendar: May 10 2024.

- [src-1c525e7a5a3e600c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11794)
- [src-750f71ba4d2a9c3f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1076)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [MyoPS++ 2024](https://www.zmic.org.cn/care_2024/track4/).

## Global screening

MRI · field evidence. Seven-centre track with variable sequence availability. [Methods](../docs/phase2_verification.md)

- [Three sequences](https://www.zmic.org.cn/care_2024/track4/) — 145 patients

- [Two sequences](https://www.zmic.org.cn/care_2024/track4/) — 24 patients

- [LGE only](https://www.zmic.org.cn/care_2024/track4/) — 81 patients

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2024.

All three primary criteria met.

- Segmentation (direct): Variable combinations of LGE, T2 and bSSFP → Myocardial pathology masks

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
