# [StructSeg2019 Task 3](../dataset-cards/r-f58dec11c3b6eb74.md) [↗](https://structseg2019.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-f58dec11c3b6eb74 | inferred |
| Dataset family id | f-3158baf707c7807f | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Chest | reported |
| Organ | Unknown | unknown |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 60 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Radiotherapy planning CT | verified_present |
| Output structure | Organ at risk contours | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Organ at risk contours | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Organ at risk segmentation | verified_present |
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
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-23

[StructSeg2019 Task 3 — structseg2019.grand-challenge.org](https://structseg2019.grand-challenge.org/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Radiotherapy planning CT, output structure = Organ at risk contours, annotation type = &#91;'Organ at risk contours'&#93;, annotation granularity = Voxel, original tasks = &#91;'Organ at risk segmentation'&#93;, disease = &#91;'Lung cancer'&#93;

[StructSeg2019 Task 3 — structseg2019.grand-challenge.org](https://structseg2019.grand-challenge.org/) — Documented original data source = Radiotherapy planning cohort shared by StructSeg tasks 3 and 4

- [src-9e6c2e38f1e77786](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8482)
- [src-57eb4d66838c3b64](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L856)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Organ at risk segmentation · Radiotherapy planning CT + Organ at risk contours · 50 shared training patients, 10 test patients per task · ev-d1f95662087d6c1f

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Organ at risk segmentation (derived): Radiotherapy planning CT → Organ at risk contours

## Chest CT screening

Thoracic Ct · partial · [1](https://structseg2019.grand-challenge.org/)

Training patients shared between tasks 3 and 4. Test overlap unconfirmed.

| Reported subset | Unit | Count |
|---|---|---|
| Training | patients | 50 |
| Test | patients | 10 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Organ at risk segmentation | Organ at risk contours | 50 shared training patients, 10 test patients per task |


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
