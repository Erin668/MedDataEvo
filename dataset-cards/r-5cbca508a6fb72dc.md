# [HiSWA-RLLS](../dataset-cards/r-5cbca508a6fb72dc.md) [↗](https://www.synapse.org/Synapse:syn54626087/wiki/626813)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-5cbca508a6fb72dc | inferred |
| Dataset family id | f-1e24df167e19e5ee | inferred |
| Release year | 2024 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Surgery | verified_present |
| Reported anatomy | Liver | reported |
| Organ | Liver | inferred |
| Reported condition | surgical phase, action, instrument | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 50 | reported |
| Number of patients | 50 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | 50 | verified_present |
| Number of qa pairs | Unknown | unknown |
| Input structure | Videos | verified_present |
| Output structure | Step labels, Task labels, Activity labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Step labels, Task labels, Activity labels | verified_present |
| Annotation granularity | Temporal hierarchy | verified_present |
| Reported label | True | reported |
| Reported task | Det, Cls | reported |
| Original tasks | Step recognition, Task recognition, Activity recognition | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Medical videos (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Detection and localisation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[HiSWA-RLLS — opencas.dkfz.de](https://opencas.dkfz.de/endovis/wp-content/uploads/2024/05/39-Endoscopic-Vision-Challenge-2024.pdf) — Source reports imaging modality: &#91;'Robot-assisted endoscopy'&#93;, input structure: Videos, anatomical region: &#91;'Liver'&#93;, medical specialty: &#91;'Surgery'&#93;, annotation type: &#91;'Step labels', 'Task labels', 'Activity labels'&#93;, annotation granularity: Temporal hierarchy, output structure: Step labels, Task labels, Activity labels, original tasks: &#91;'Step recognition', 'Task recognition', 'Activity recognition'&#93;

[HiSWA-RLLS — opencas.dkfz.de](https://opencas.dkfz.de/endovis/wp-content/uploads/2024/05/39-Endoscopic-Vision-Challenge-2024.pdf) — Source reports number of videos: 50, number of patients: 50

- [src-30b397247a1c2fcc](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L18210)
- [src-2d03cd15dc379444](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1533)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Activity recognition · Videos + Activity labels · release task · ev-fe636c51ebb85663
- Step recognition · Videos + Step labels · release task · ev-fe636c51ebb85663
- Task recognition · Videos + Task labels · release task · ev-fe636c51ebb85663

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Activity recognition (derived): Videos → Activity labels

- Step recognition (derived): Videos → Step labels

- Task recognition (derived): Videos → Task labels

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://opencas.dkfz.de/endovis/wp-content/uploads/2024/05/39-Endoscopic-Vision-Challenge-2024.pdf) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54626087/wiki)

Four steps, 12 tasks and 34 activities.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Step recognition | Step labels | Unknown |
| Task recognition | Task labels | Unknown |
| Activity recognition | Activity labels | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
