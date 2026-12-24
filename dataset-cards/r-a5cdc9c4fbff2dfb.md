# [ImageCLEFtuberculosis 2018](../dataset-cards/r-a5cdc9c4fbff2dfb.md) [↗](https://www.imageclef.org/2018/tuberculosis)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a5cdc9c4fbff2dfb | inferred |
| Dataset family id | f-c506be05d90d0b02 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Chest | reported |
| Organ | Unknown | unknown |
| Reported condition | Tuberculosis | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 1513 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Chest CT | verified_present |
| Output structure | Resistance;TB type;Severity | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Resistance, TB type, Severity | verified_present |
| Annotation granularity | Patient | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Drug resistance prediction, Tuberculosis typing, Severity scoring | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | TB typing expansion including repeated patients | verified_present |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [ImageCLEFtuberculosis 2018](../dataset-cards/r-a5cdc9c4fbff2dfb.md) [↗](https://www.imageclef.org/2018/tuberculosis) | derived_from | [ImageCLEF 2017 Tuberculosis](../dataset-cards/r-fec7082b862c58ea.md) [↗](https://www.imageclef.org/2017/tuberculosis) | [TB typing expansion including repeated patients](https://www.imageclef.org/2018/tuberculosis) — TB typing expansion including repeated patients |

## Evidence

Latest verified release field: 2026-12-23

[ImageCLEFtuberculosis 2018 — www.imageclef.org](https://www.imageclef.org/2018/tuberculosis) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Chest CT, output structure = Resistance;TB type;Severity, annotation type = &#91;'Resistance', 'TB type', 'Severity'&#93;, annotation granularity = Patient, original tasks = &#91;'Drug resistance prediction', 'Tuberculosis typing', 'Severity scoring'&#93;, disease = &#91;'Tuberculosis'&#93;, homepage url = https://www.imageclef.org/2018/tuberculosis

[ImageCLEFtuberculosis 2018 — www.imageclef.org](https://www.imageclef.org/2018/tuberculosis) — TB typing expansion including repeated patients

- [src-04ec639941476005](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L10594)
- [src-fa9111867355158f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L988)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Drug resistance prediction · Chest CT + Resistance · release task · ev-a8be816595c27956
- Severity scoring · Chest CT + Severity · release task · ev-a8be816595c27956
- Tuberculosis typing · Chest CT + TB type · release task · ev-a8be816595c27956

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Drug resistance prediction (derived): Chest CT → Resistance

- Severity scoring (derived): Chest CT → Severity

- Tuberculosis typing (derived): Chest CT → TB type

## Chest CT screening

Thoracic Ct · partial · [1](https://www.imageclef.org/2018/tuberculosis)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Drug resistance prediction | Resistance | Unknown |
| Tuberculosis typing | TB type | Unknown |
| Severity scoring | Severity | Unknown |

- [derived_from](r-fec7082b862c58ea.md) — TB typing expansion including repeated patients [Source](https://www.imageclef.org/2018/tuberculosis)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
