# [StructSeg2019 Task 4](../dataset-cards/r-0ba9ea65b0ef877a.md) [↗](https://structseg2019.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-0ba9ea65b0ef877a | inferred |
| Dataset family id | f-bad88755b2ad9795 | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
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
| Output structure | Gross tumour volume contours | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Gross tumour volume contours | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Gross tumour volume segmentation | verified_present |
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

[StructSeg2019 Task 4 — structseg2019.grand-challenge.org](https://structseg2019.grand-challenge.org/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Radiotherapy planning CT, output structure = Gross tumour volume contours, annotation type = &#91;'Gross tumour volume contours'&#93;, annotation granularity = Voxel, original tasks = &#91;'Gross tumour volume segmentation'&#93;, disease = &#91;'Lung cancer'&#93;

[StructSeg2019 Task 4 — structseg2019.grand-challenge.org](https://structseg2019.grand-challenge.org/) — Documented original data source = Radiotherapy planning cohort shared by StructSeg tasks 3 and 4

- [src-b11121269723e93e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8498)
- [src-a7ae5aa57cc2d60d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L857)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Gross tumour volume segmentation · Radiotherapy planning CT + Gross tumour volume contours · 50 shared training patients, 10 test patients per task · ev-6dfaa21fb5273c7a

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Gross tumour volume segmentation (derived): Radiotherapy planning CT → Gross tumour volume contours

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
| Gross tumour volume segmentation | Gross tumour volume contours | 50 shared training patients, 10 test patients per task |

- [related view](r-f58dec11c3b6eb74.md) — Same 50 training patients, independent annotations. No direction of derivation established. [Source](https://structseg2019.grand-challenge.org/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
