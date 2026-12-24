# [CADA-RRE](../dataset-cards/r-d6e38cf6e855bee7.md) [↗](https://cada-rre.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-d6e38cf6e855bee7 | inferred |
| Dataset family id | f-5ceaca7c7810379a | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Cerebral aneurysm | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | 3D DSA | reported |
| Reported scale | 131 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Cerebral angiographic volume | verified_present |
| Output structure | Rupture status | verified_present |
| Sample representation | Cerebral angiographic volume + Rupture status | verified_present |
| Annotation type | Rupture status | verified_present |
| Annotation granularity | Lesion | verified_present |
| Reported label | True | reported |
| Reported task | Seg/Cls | reported |
| Original tasks | Classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Overview - CADA - Rupture Risk Estimation - Grand Challenge](https://cada-rre.grand-challenge.org/) — CADA task view. Do not sum across tasks.

- [src-3b97ca11a77856a9](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16946)
- [src-2fb9b0899d58f8a0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1437)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [CADA-RRE](https://cada-rre.grand-challenge.org/).

## Global screening

Other imaging · field evidence. Clinical acquisition for diagnostic and treatment decisions. Rupture labels are per aneurysm. Shared task views are not additive. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year, supervision, target_capabilities.

- Classification (direct): Cerebral angiographic volume → Rupture status

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
