# [CHAOS CT](../dataset-cards/r-d7fee76dbd7c5f42.md) [↗](https://chaos.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-d7fee76dbd7c5f42 | inferred |
| Dataset family id | f-3cf6b01bd78d22d7 | inferred |
| Release year | 2019 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Liver | reported |
| Organ | Liver | inferred |
| Reported condition | Healthy subjects | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 40 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Liver CT volume | verified_present |
| Output structure | Liver mask | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Liver mask | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[CHAOS CT — zenodo.org](https://zenodo.org/records/3431873) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT'&#93;, anatomical region = &#91;'Liver'&#93;, input structure = Liver CT volume, output structure = Liver mask, annotation type = &#91;'Liver mask'&#93;, annotation granularity = Voxel, original tasks = &#91;'Segmentation'&#93;

[CHAOS CT — zenodo.org](https://zenodo.org/records/3431873) — Documented release year = 2019

[CHAOS CT — The CT component has a liver target. No transfer of MR targets.](https://zenodo.org/records/3431873) — The CT component has a liver target. No transfer of MR targets.

- [src-274ae2dcc55f6d05](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7826)
- [src-3b62eca615e8b20a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L815)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, supervision, objective.

Identity evidence: [CHAOS CT](https://zenodo.org/records/3431873).

- Segmentation · Liver CT volume + Liver mask · release task · ev-981d315efb885814

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: unresolved.

All three primary criteria met.

- Segmentation (derived): Liver CT volume → Liver mask

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Abdominal Ct · partial · [1](https://zenodo.org/records/3431873)

| Reported subset | Unit | Count |
|---|---|---|
| Training | cases | 20 |
| Test | cases | 20 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Liver mask | Unknown |


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
