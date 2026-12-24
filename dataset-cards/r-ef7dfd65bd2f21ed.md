# [CrossMoDA2023](../dataset-cards/r-ef7dfd65bd2f21ed.md) [↗](https://crossmoda-challenge.ml/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ef7dfd65bd2f21ed | inferred |
| Dataset family id | f-20b4b4fbea783c96 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Vestibular Schwannoma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 544 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Tumour compartment segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[crossMoDA Challenge: Evolution of Cross-Modality Domain Adaptation Techniques for Vestibular Schwannoma and Cochlea Segmentation from 2021 to 2023](https://arxiv.org/abs/2506.12006) — CrossMoDA series report describes changes in target definition.

- [src-6eb32ea6037ce5ea](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12002)
- [src-7ffd94add692f20b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1089)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Tumour compartment segmentation (unknown): No unique binding

## Brain MRI screening

Limited Evidence · partial · [1](https://arxiv.org/abs/2506.12006)

CrossMoDA series report describes changes in target definition.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumour compartment segmentation | Unknown | Unknown |


[Methods and open questions](../docs/brain_mri_verification_report.md)
