# [INSPECT](../dataset-cards/r-c7fcd4c3ff2f044a.md) [↗](https://som-shahlab.github.io/inspect-website/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c7fcd4c3ff2f044a | inferred |
| Dataset family id | f-dc06049521be9c71 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lungs | reported |
| Organ | Unknown | unknown |
| Reported condition | Pulmonary embolism | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 23248 | reported |
| Number of patients | 19402 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | CTPA with EHR and report | verified_present |
| Output structure | Diagnosis and outcomes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Diagnosis and outcomes | verified_present |
| Annotation granularity | Examination | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Diagnosis, Prognosis | verified_present |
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
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-23

[INSPECT — som-shahlab.github.io](https://som-shahlab.github.io/inspect-website/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT pulmonary angiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = CTPA with EHR and report, output structure = Diagnosis and outcomes, annotation type = &#91;'Diagnosis and outcomes'&#93;, annotation granularity = Examination, original tasks = &#91;'Diagnosis', 'Prognosis'&#93;, number of patients = 19402, disease = &#91;'Pulmonary embolism'&#93;, homepage url = https://som-shahlab.github.io/inspect-website/

- [src-d75dc298d104efbc](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11618)
- [src-3f9d98071848f4eb](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1052)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Diagnosis · Task output is not isolated in the verified claim · release task · ev-6e03eac769002864
- Prognosis · Task output is not isolated in the verified claim · release task · ev-6e03eac769002864

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Diagnosis (unknown): Task output is not isolated in the verified claim

- Prognosis (unknown): Task output is not isolated in the verified claim

## Chest CT screening

Specialized Ct · partial · [1](https://som-shahlab.github.io/inspect-website/)

| Reported subset | Unit | Count |
|---|---|---|
| CTPA examinations | studies | 23248 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Diagnosis | Diagnosis and outcomes | Unknown |
| Prognosis | Diagnosis and outcomes | Unknown |


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
