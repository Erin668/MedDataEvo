# [MSD04 Hippocampus](../dataset-cards/r-c3f323eedc97d73b.md) [↗](http://medicaldecathlon.com/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c3f323eedc97d73b | inferred |
| Dataset family id | f-c25018664b040b14 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Hippocampus | reported |
| Organ | Unknown | unknown |
| Reported condition | Anatomical segmentation | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 394 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | 394 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | T1 hippocampal volume | verified_present |
| Output structure | Anterior and posterior hippocampal masks | verified_present |
| Sample representation | T1 hippocampal volume + Anterior and posterior hippocampal masks | verified_present |
| Annotation type | Anterior and posterior hippocampal masks | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (verified_present)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[The Medical Segmentation Decathlon](https://arxiv.org/pdf/2106.05735) — The text reports 195 source images. Table counts refer to hippocampal volumes.

- [src-d0772de8f18f56ca](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12834)
- [src-a4047cf13ce16e1e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1141)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- Segmentation (direct): T1 hippocampal volume → Anterior and posterior hippocampal masks

## Brain MRI screening

Brain Mri · partial · [1](https://arxiv.org/pdf/2106.05735)

The text reports 195 source images. Table counts refer to hippocampal volumes.

| Reported subset | Unit | Count |
|---|---|---|
| Training | volumes | 263 |
| Test | volumes | 131 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Anterior and posterior hippocampal masks | Unknown |

- [Documented use](https://arxiv.org/pdf/2112.04489) — Learn2Reg Hippocampus MR — The registration paper explicitly identifies prior Decathlon use. Publication dates differ from task dates.

[Methods and open questions](../docs/brain_mri_verification_report.md)
