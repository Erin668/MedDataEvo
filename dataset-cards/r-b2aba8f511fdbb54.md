# [Learn2Reg NLST](../dataset-cards/r-b2aba8f511fdbb54.md) [↗](https://learn2reg.grand-challenge.org/learn2reg-2022/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-b2aba8f511fdbb54 | inferred |
| Dataset family id | f-3ccdb330234f6327 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Thorax | reported |
| Organ | Unknown | unknown |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 420 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Paired screening lung CT | verified_present |
| Output structure | Displacement field | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Displacement field | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Reg | reported |
| Original tasks | Image registration | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | NLST CT registration benchmark | verified_present |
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

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [Learn2Reg NLST](../dataset-cards/r-b2aba8f511fdbb54.md) [↗](https://learn2reg.grand-challenge.org/learn2reg-2022/) | derived_from | [National Lung Screening Trial (NLST)](../dataset-cards/r-50a88ba855f11a9a.md) [↗](https://www.cancerimagingarchive.net/collection/nlst/) | [NLST CT registration benchmark](https://learn2reg.grand-challenge.org/learn2reg-2022/) — NLST CT registration benchmark |

## Evidence

Latest verified release field: 2026-12-23

[Learn2Reg NLST — learn2reg.grand-challenge.org](https://learn2reg.grand-challenge.org/learn2reg-2022/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Paired screening lung CT, output structure = Displacement field, annotation type = &#91;'Displacement field'&#93;, annotation granularity = Voxel, original tasks = &#91;'Image registration'&#93;, homepage url = https://learn2reg.grand-challenge.org/learn2reg-2022/

[Learn2Reg NLST — learn2reg.grand-challenge.org](https://learn2reg.grand-challenge.org/learn2reg-2022/) — NLST CT registration benchmark

[Learn2Reg NLST — learn2reg.grand-challenge.org](https://learn2reg.grand-challenge.org/learn2reg-2022/) — Documented original data source = NLST

- [src-9b2791e6003b6b80](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8530)
- [src-e9f8e42421f8117b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L859)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Image registration · Paired screening lung CT + Displacement field · release task · ev-d2482328fe11eea1

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Image registration (derived): Paired screening lung CT → Displacement field

## Chest X-ray screening

Excluded · Source not established

Imported scope identifies a different anatomical target, procedure or imaging modality.


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Thoracic Ct · partial · [1](https://learn2reg.grand-challenge.org/learn2reg-2022/) [2](https://learn2reg.grand-challenge.org/oncoreg/)

Learn2Reg 2022 Task 1. No published one-to-one crosswalk assumed.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Image registration | Displacement field | Unknown |

- [Documented use](https://learn2reg.grand-challenge.org/oncoreg/) — OncoReg lesion evaluation
- [derived_from](r-50a88ba855f11a9a.md) — NLST CT registration benchmark [Source](https://learn2reg.grand-challenge.org/learn2reg-2022/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
