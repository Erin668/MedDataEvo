# [SLIVER07](../dataset-cards/r-c6cbe037bd6a787b.md) [↗](https://sliver07.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c6cbe037bd6a787b | inferred |
| Dataset family id | f-32c882b7e950fa50 | inferred |
| Release year | 2007 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Liver | reported |
| Organ | Liver | inferred |
| Reported condition | Liver | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 30 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Liver CT volume | verified_present |
| Output structure | Liver segmentation mask | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Liver segmentation mask | verified_present |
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
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-23

[SLIVER07 — sliver07.grand-challenge.org](https://sliver07.grand-challenge.org/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT'&#93;, anatomical region = &#91;'Liver'&#93;, input structure = Liver CT volume, output structure = Liver segmentation mask, annotation type = &#91;'Liver segmentation mask'&#93;, annotation granularity = Voxel, original tasks = &#91;'Segmentation'&#93;

[SLIVER07 — sliver07.grand-challenge.org](https://sliver07.grand-challenge.org/) — Documented homepage url = https://sliver07.grand-challenge.org/

- [src-da9d0547359e70db](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7778)
- [src-cf259566779b09f6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L812)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Segmentation · Liver CT volume + Liver segmentation mask · release task · ev-938ecee858382cb1

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Segmentation (derived): Liver CT volume → Liver segmentation mask

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Abdominal Ct · partial · [1](https://sliver07.grand-challenge.org/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Liver segmentation mask | Unknown |


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
