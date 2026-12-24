# [NIH PA expert test labels](../dataset-cards/r-a1fb7b3f6f8e435d.md) [↗](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a1fb7b3f6f8e435d | inferred |
| Dataset family id | f-247f572b01566e77 | inferred |
| Release year | Unknown | unknown |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Unknown | unknown |
| Organ | Unknown | unknown |
| Reported condition | Unknown | unknown |
| Clinical procedure | Unknown | unknown |
| Reported modality | Unknown | unknown |
| Reported scale | Unknown | unknown |
| Number of patients | Unknown | unknown |
| Number of images | 810 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | PA view from the four-finding test partition | verified_present |
| Output structure | Fourteen findings/Normality | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Fourteen findings, Normality | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | Unknown | unknown |
| Reported task | Unknown | unknown |
| Original tasks | Finding classification, Normality assessment | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | PA test subset with new expert labels. | verified_present |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Unknown year; Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Other or unknown representations (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [NIH PA expert test labels](../dataset-cards/r-a1fb7b3f6f8e435d.md) [↗](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) | derived_from | [NIH four-finding adjudication](../dataset-cards/r-2794ded36d36ff0e.md) [↗](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) | [PA test subset with new expert labels.](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) — PA test subset with new expert labels. |

## Evidence

Latest verified release field: 2026-12-23

[NIH PA expert test labels — docs.cloud.google.com](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) — Documented original tasks = &#91;'Finding classification', 'Normality assessment'&#93;, input structure = PA view from the four-finding test partition, output structure = Fourteen findings/Normality, annotation type = &#91;'Fourteen findings', 'Normality'&#93;, annotation granularity = Image, medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, number of images = 810, number of annotators = 5, publication year = 2021, homepage url = https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest

[NIH PA expert test labels — docs.cloud.google.com](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) — PA test subset with new expert labels.

- [src-a1fb7b3f6f8e435d](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- Finding classification · Task output is not isolated in the verified claim · release task · ev-1564cf83f8dd1942
- Normality assessment · Task output is not isolated in the verified claim · release task · ev-1564cf83f8dd1942

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Finding classification (unknown): Task output is not isolated in the verified claim

- Normality assessment (unknown): Task output is not isolated in the verified claim

## Chest X-ray screening

Linked Annotations · partial · [1](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)

Three readers form the reference vote within a five-reader study.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Finding classification | Fourteen findings/Normality | Unknown |
| Normality assessment | Fourteen findings/Normality | Unknown |

- [derived_from](r-2794ded36d36ff0e.md) — PA test subset with new expert labels. [Source](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)

[Methods and open questions](../docs/chest_xray_verification_report.md)
