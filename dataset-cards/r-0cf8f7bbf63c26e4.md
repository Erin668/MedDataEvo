# [EndoVis2023-SIMS](../dataset-cards/r-0cf8f7bbf63c26e4.md) [↗](https://www.synapse.org/%5C#%21Synapse:syn47193563/wiki/620035)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-0cf8f7bbf63c26e4 | inferred |
| Dataset family id | f-f478031e214bfe55 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Surgery | verified_present |
| Reported anatomy | NA | reported |
| Organ | Unknown | unknown |
| Reported condition | Endoscopy | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 0 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Frames | verified_present |
| Output structure | Type masks, Instance IDs, Subtype masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Type masks, Instance IDs, Subtype masks | verified_present |
| Annotation granularity | Pixel and instance | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Instrument type segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[EndoVis2023-SIMS — repo-prod.prod.sagebase.org](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn47193563/wiki/621973) — Source reports imaging modality: &#91;'Endoscopy'&#93;, input structure: Frames, medical specialty: &#91;'Surgery'&#93;, annotation type: &#91;'Type masks', 'Instance IDs', 'Subtype masks'&#93;, annotation granularity: Pixel and instance, output structure: Type masks, Instance IDs, Subtype masks, original tasks: &#91;'Instrument type segmentation'&#93;

- [src-1d91ecc9608940ce](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6210)
- [src-afa08bf25c572847](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L656)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Instrument type segmentation · Frames + Type masks, Instance IDs, Subtype masks · release task · ev-0a2ee67ed0fcad20

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Instrument type segmentation (derived): Frames → Type masks, Instance IDs, Subtype masks

## Endoscopy screening

Endoscopy · partial · [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn47193563/wiki/621973)

Four domains spanning robotic and laparoscopic imaging.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Instrument type segmentation | Type masks | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
