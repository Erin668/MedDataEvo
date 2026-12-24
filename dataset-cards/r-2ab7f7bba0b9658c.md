# [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) [↗](https://data.mendeley.com/datasets/jctsfj2sfn/1)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-2ab7f7bba0b9658c | inferred |
| Dataset family id | f-b09dcd92a72e4150 | inferred |
| Release year | 2021 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | COVID-19, Pneumonia | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 4.6k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 4575 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | PA image with metadata | verified_present |
| Output structure | COVID-19, pneumonia or normal | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | COVID-19, pneumonia or normal | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | False | reported |
| Reported task | Cls | reported |
| Original tasks | Three-class classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | NIH collection named in the source list. | verified_present |
| Access type | Public subject to licence | verified_present |
| Licence | CC BY 4.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) [↗](https://data.mendeley.com/datasets/jctsfj2sfn/1) | derived_from | [Chest X-ray](../dataset-cards/r-df729c8b50341745.md) [↗](https://www.kaggle.com/paultimothymooney/chest-xray-pneumonia) | [Kaggle collection named in the source list.](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Kaggle collection named in the source list. |
| [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) [↗](https://data.mendeley.com/datasets/jctsfj2sfn/1) | derived_from | [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) [↗](https://www.kaggle.com/nih-chest-xrays/data) | [NIH collection named in the source list.](https://data.mendeley.com/datasets/jctsfj2sfn/1) — NIH collection named in the source list. |

## Evidence

Latest verified release field: 2026-12-24

[Chest X-ray PA Dataset — data.mendeley.com](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = PA image with metadata, output structure = COVID-19, pneumonia or normal, annotation type = &#91;'COVID-19, pneumonia or normal'&#93;, annotation granularity = Image, original tasks = &#91;'Three-class classification'&#93;, number of images = 4575, disease = &#91;'COVID-19', 'Pneumonia'&#93;

[Chest X-ray PA Dataset — data.mendeley.com](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Documented release year = 2021

[Chest X-ray PA Dataset — data.mendeley.com](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Documented licence = CC BY 4.0, access type = Public subject to licence

[Chest X-ray PA Dataset — data.mendeley.com](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Kaggle collection named in the source list.

[Chest X-ray PA Dataset — data.mendeley.com](https://data.mendeley.com/datasets/jctsfj2sfn/1) — NIH collection named in the source list.

[Chest X-ray PA Dataset — Three radiographic categories in the PA release.](https://data.mendeley.com/datasets/jctsfj2sfn/1) — Three radiographic categories in the PA release.

- [src-0c80f81d781e6015](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1362)
- [src-c14dd89115cdb628](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L288)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, supervision, objective, scale, reuse.

Identity evidence: [Chest X-ray PA Dataset](https://data.mendeley.com/datasets/jctsfj2sfn/1).

- Three-class classification · PA image with metadata + COVID-19, pneumonia or normal · release task · ev-14310fa74da92024

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: unresolved.

All three primary criteria met.

- Three-class classification (derived): PA image with metadata → COVID-19, pneumonia or normal

## Chest X-ray screening

Chest Radiography · partial · [1](https://data.mendeley.com/datasets/jctsfj2sfn/1)

Includes 912 already augmented examples. These are not additional patients.

| Reported subset | Unit | Count |
|---|---|---|
| COVID sources | images | 613 |
| Previously augmented | images | 912 |
| Pneumonia | images | 1525 |
| Normal | images | 1525 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Three-class classification | COVID-19, pneumonia or normal | Unknown |

- [derived_from](r-df729c8b50341745.md) — Kaggle collection named in the source list. [Source](https://data.mendeley.com/datasets/jctsfj2sfn/1)
- [derived_from](r-1bee3311faaca48b.md) — NIH collection named in the source list. [Source](https://data.mendeley.com/datasets/jctsfj2sfn/1)

[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
