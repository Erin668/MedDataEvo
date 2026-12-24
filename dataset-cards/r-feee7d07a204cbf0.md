# [BraTS 2020](../dataset-cards/r-feee7d07a204cbf0.md) [↗](https://www.med.upenn.edu/cbica/brats2020/data.html)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-feee7d07a204cbf0 | inferred |
| Dataset family id | f-144730975163d164 | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Glioma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 660 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | T1, T1Gd, T2 and FLAIR volumes | verified_present |
| Output structure | Tumour masks &#124; Survival in days | verified_present |
| Sample representation | T1, T1Gd, T2 and FLAIR volumes + Tumour masks &#124; T1, T1Gd, T2 and FLAIR volumes + Survival in days | verified_present |
| Annotation type | Tumour masks, Survival in days | verified_present |
| Annotation granularity | Voxel and case | verified_present |
| Reported label | True | reported |
| Reported task | Seg/Surv | reported |
| Original tasks | Tumour subregion segmentation, Overall survival prediction, Segmentation uncertainty estimation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Historical challenge registration | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks, Clinical outcomes and future observations (verified_present)
- Segmentation, Future prediction (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Multimodal Brain Tumor Segmentation Challenge 2020: Data &#124; CBICA &#124; Perelman School of Medicine at the University of Pennsylvania](https://www.med.upenn.edu/cbica/brats2020/data.html) — Task eligibility varies. No pooling across tasks or editions.

[Multimodal Brain Tumor Segmentation Challenge 2020: Tasks &#124; CBICA &#124; Perelman School of Medicine at the University of Pennsylvania](https://www.med.upenn.edu/cbica/brats2020/tasks.html) — Uncertainty maps are model outputs evaluated against segmentation references. Survival eligibility is separate.

[BraTS 2020 — Edition-specific organizer timeline records training availability.](https://www.med.upenn.edu/cbica/brats2020/) — Edition-specific organizer timeline records training availability.

[BraTS 2020 — Distinct segmentation and survival prediction targets. Survival is conditional on case e](https://www.med.upenn.edu/cbica/brats2020/data.html) — Distinct segmentation and survival prediction targets. Survival is conditional on case eligibility.

- [src-c914aeda09d79de2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12738)
- [src-4700167d9411a468](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1135)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/data.html).

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2020.

All three primary criteria met.

- Overall survival prediction (derived): T1, T1Gd, T2 and FLAIR volumes → Survival in days

- Segmentation uncertainty estimation (unknown): No unique binding

- Tumour subregion segmentation (derived): T1, T1Gd, T2 and FLAIR volumes → Tumour masks

## Brain MRI screening

Brain Mri · partial · [1](https://www.med.upenn.edu/cbica/brats2020/data.html) [2](https://www.med.upenn.edu/cbica/brats2020/tasks.html) [3](https://arxiv.org/pdf/2112.10074#page=9)

Uncertainty maps are model outputs evaluated against segmentation references. Survival eligibility is separate. Unverified edition dates and rights remain open where absent.

| Reported subset | Unit | Count |
|---|---|---|
| QU-BraTS 2020 description | patients | 369 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumour subregion segmentation | Tumour masks | Segmentation track |
| Overall survival prediction | Survival in days | GTR evaluation |
| Segmentation uncertainty estimation | Segmentation references | Uncertainty track |

- [Documented use](https://arxiv.org/pdf/2112.10074#page=9) — Uncertainty evaluation
- [derived_from](r-e1007e75608c624f.md) — Preoperative GBM cases included. Exact label file identity unresolved. [Source](https://www.med.upenn.edu/cbica/brats2020/data.html)
- [derived_from](r-850fdab39ba5d432.md) — Preoperative LGG cases included. Exact label file identity unresolved. [Source](https://www.med.upenn.edu/cbica/brats2020/data.html)
- [derived_from](r-6d0e16727ad3de1e.md) — The organisers document reuse of expert-labelled 2012 and 2013 data in the later series. The intersection is unquantified. [Source](https://www.med.upenn.edu/cbica/brats2020/data.html)

[Methods and open questions](../docs/brain_mri_verification_report.md)
