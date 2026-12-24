# [BraTS 2016](../dataset-cards/r-813df8ecfefa7d84.md) [↗](https://www.med.upenn.edu/cbica/brats2020/data.html)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-813df8ecfefa7d84 | inferred |
| Dataset family id | f-d7efb57e4c37cae8 | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Glioma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 391 | reported |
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
| Reported task | Seg/Prog | reported |
| Original tasks | Tumour segmentation | verified_present |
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

[Multimodal Brain Tumor Segmentation Challenge 2020: Data &#124; CBICA &#124; Perelman School of Medicine at the University of Pennsylvania](https://www.med.upenn.edu/cbica/brats2020/data.html) — TCIA pre- and postoperative mixture with algorithm-fused masks. Excluded from the later curated series.

- [src-fe6e53234423a1bb](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12674)
- [src-367036d6038da35a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1131)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Tumour segmentation (unknown): No unique binding

## Brain MRI screening

Brain Mri · partial · [1](https://www.med.upenn.edu/cbica/brats2020/data.html)

TCIA pre- and postoperative mixture with algorithm-fused masks. Excluded from the later curated series. Unverified edition dates and rights remain open where absent.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumour segmentation | Unknown | Unknown |

- [Documented use](https://arxiv.org/pdf/2106.05735) — MSD01 BrainTumour — The authors report a subset of the 2016 and 2017 challenge data.

[Methods and open questions](../docs/brain_mri_verification_report.md)
