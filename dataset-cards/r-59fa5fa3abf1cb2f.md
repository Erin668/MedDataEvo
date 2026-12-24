# [KiTS21](../dataset-cards/r-59fa5fa3abf1cb2f.md) [↗](https://github.com/neheller/kits21)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-59fa5fa3abf1cb2f | inferred |
| Dataset family id | f-kits-challenges | verified_present |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Kidneys | reported |
| Organ | Unknown | unknown |
| Reported condition | Kidney diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 400 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Kidney CT volume | verified_present |
| Output structure | Multiple delineations per instance | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Multiple delineations per instance | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Training reuses all 300 KiTS19 identifiers. | verified_present |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [KiTS21](../dataset-cards/r-59fa5fa3abf1cb2f.md) [↗](https://github.com/neheller/kits21) | derived_from | [KiTS19](../dataset-cards/r-1515c2195ec2c03b.md) [↗](https://kits.lib.umn.edu/) | [Training reuses all 300 KiTS19 identifiers.](https://kits-challenge.org/kits23/) — Training reuses all 300 KiTS19 identifiers. |
| [KiTS23](../dataset-cards/r-763546dd3733edab.md) [↗](https://kits-challenge.org/kits23/) | derived_from | [KiTS21](../dataset-cards/r-59fa5fa3abf1cb2f.md) [↗](https://github.com/neheller/kits21) | [Training includes the former 300 training cases.](https://kits-challenge.org/kits23/) — Training includes the former 300 training cases. |

## Evidence

Latest verified release field: 2026-12-24

[KiTS21 — github.com](https://github.com/neheller/kits21) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT'&#93;, anatomical region = &#91;'Kidney'&#93;, input structure = Kidney CT volume, output structure = Multiple delineations per instance, annotation type = &#91;'Multiple delineations per instance'&#93;, annotation granularity = Voxel, original tasks = &#91;'Segmentation'&#93;, disease = &#91;'Kidney tumours'&#93;

[KiTS21 — kits-challenge.org](https://kits-challenge.org/kits23/) — Training reuses all 300 KiTS19 identifiers.

[KiTS21 — github.com](https://github.com/neheller/kits21) — Documented homepage url = https://github.com/neheller/kits21

[KiTS 2021 Challenge](https://kits-challenge.org/kits23/) — KiTS21 denotes KiTS 2021 Challenge. Catalogue spelling retained. This identifies the resource and does not certify a particular file revision.

- [src-87e725e46db70ab2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7874)
- [src-8a0aff3b0080fdae](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L818)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

Identity evidence: [KiTS21](https://kits-challenge.org/kits23/).

- Segmentation · Kidney CT volume + Multiple delineations per instance · release task · ev-ccdd0b88adc7e3c6

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year, supervision, target_capabilities.

- Segmentation (derived): Kidney CT volume → Multiple delineations per instance

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Abdominal Ct · partial · [1](https://github.com/neheller/kits21) [2](https://kits-challenge.org/kits23/)

| Reported subset | Unit | Count |
|---|---|---|
| Training IDs 00000 through 00299 | cases | 300 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | Multiple delineations per instance | Unknown |

- [Documented use](https://kits-challenge.org/kits23/) — Training includes the former 300 training cases.
- [derived_from](r-1515c2195ec2c03b.md) — Training reuses all 300 KiTS19 identifiers. [Source](https://kits-challenge.org/kits23/)

[Methods and open questions](../docs/abdominal_ct_verification_report.md)
