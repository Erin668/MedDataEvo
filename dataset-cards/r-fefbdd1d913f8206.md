# [Chest XR COVID-19](../dataset-cards/r-fefbdd1d913f8206.md) [↗](https://cxr-covid19.grand-challenge.org)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-fefbdd1d913f8206 | inferred |
| Dataset family id | f-c4c904ce0db11bbf | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | COVID-19 | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 21.4k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Chest radiograph | verified_present |
| Output structure | COVID-19, pneumonia or healthy | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | COVID-19, pneumonia or healthy | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Three-class classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-23

[Chest XR COVID-19 — cxr-covid19.grand-challenge.org](https://cxr-covid19.grand-challenge.org/CXR-COVID19/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Chest radiograph, output structure = COVID-19, pneumonia or healthy, annotation type = &#91;'COVID-19, pneumonia or healthy'&#93;, annotation granularity = Image, original tasks = &#91;'Three-class classification'&#93;, disease = &#91;'COVID-19', 'Pneumonia'&#93;

- [src-0b3db8ef8ce15477](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1330)
- [src-2e904233fa6dc4b1](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L286)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Three-class classification · Chest radiograph + COVID-19, pneumonia or healthy · release task · ev-65a7ee6a8ed9e6f3

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Three-class classification (derived): Chest radiograph → COVID-19, pneumonia or healthy

## Chest X-ray screening

Chest Radiography · partial · [1](https://cxr-covid19.grand-challenge.org/CXR-COVID19/)

Registration closed.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Three-class classification | COVID-19, pneumonia or healthy | Unknown |


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
