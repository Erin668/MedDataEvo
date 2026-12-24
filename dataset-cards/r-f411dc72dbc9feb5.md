# [Parse2022](../dataset-cards/r-f411dc72dbc9feb5.md) [↗](https://parse2022.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-f411dc72dbc9feb5 | inferred |
| Dataset family id | f-69ba666cca1add23 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Pulmonary artery | reported |
| Organ | Unknown | unknown |
| Reported condition | Pulmonary hypertension | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 200 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Chest CT | verified_present |
| Output structure | Pulmonary artery masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Pulmonary artery masks | verified_present |
| Annotation granularity | Vessel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Pulmonary artery segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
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

Latest verified release field: 2026-12-23

[Parse2022 — parse2022.grand-challenge.org](https://parse2022.grand-challenge.org/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Chest CT, output structure = Pulmonary artery masks, annotation type = &#91;'Pulmonary artery masks'&#93;, annotation granularity = Vessel, original tasks = &#91;'Pulmonary artery segmentation'&#93;

- [src-7ce1173547d3a50d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8322)
- [src-40ae659d27957f8b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L846)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Pulmonary artery segmentation · Chest CT + Pulmonary artery masks · release task · ev-a4b6a54345fcc327

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Pulmonary artery segmentation (derived): Chest CT → Pulmonary artery masks

## Chest CT screening

Thoracic Ct · partial · [1](https://parse2022.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Pulmonary artery segmentation | Pulmonary artery masks | Unknown |


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
