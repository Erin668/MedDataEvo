# [Learn2Reg Hippocampus MR](../dataset-cards/r-70bdbad50fb56cae.md) [↗](https://learn2reg.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-70bdbad50fb56cae | inferred |
| Dataset family id | f-496065cc171cccd0 | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Anatomical segmentation | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 263 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | 394 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Moving and fixed MR volumes | verified_present |
| Output structure | Spatial transformation | verified_present |
| Sample representation | Moving and fixed MR volumes + Anatomical labels for evaluation | verified_present |
| Annotation type | Anatomical region labels | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Reg | reported |
| Original tasks | Registration | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Learn2Reg](https://arxiv.org/pdf/2112.04489) — Labels assess correspondence between subjects. Pairs are not independent participants.

- [src-9819a9a076adb41c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12082)
- [src-191beb742eaa6d4f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1094)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Registration (direct): Moving and fixed MR volumes → Spatial transformation

## Brain MRI screening

Brain Mri · partial · [1](https://arxiv.org/pdf/2112.04489)

Labels assess correspondence between subjects. Pairs are not independent participants.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Registration | Hippocampal head and tail | Evaluation structures |

- [derived_from](r-c3f323eedc97d73b.md) — The registration paper explicitly identifies prior Decathlon use. Publication dates differ from task dates. [Source](https://arxiv.org/pdf/2112.04489)

[Methods and open questions](../docs/brain_mri_verification_report.md)
