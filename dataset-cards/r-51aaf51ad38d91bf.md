# [MIDRC-RICORD-1B](../dataset-cards/r-51aaf51ad38d91bf.md) [↗](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-51aaf51ad38d91bf | inferred |
| Dataset family id | f-e4516e83f9ad4456 | inferred |
| Release year | 2021 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Chest | reported |
| Organ | Unknown | unknown |
| Reported condition | COVID-19 negative | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 120 | reported |
| Number of patients | 117 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | 120 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Negative thoracic CT | verified_present |
| Output structure | COVID-negative status | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | COVID-negative status | verified_present |
| Annotation granularity | Examination | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Negative control evaluation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY-NC 4.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[MIDRC-RICORD-1B — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Negative thoracic CT, output structure = COVID-negative status, annotation type = &#91;'COVID-negative status'&#93;, annotation granularity = Examination, original tasks = &#91;'Negative control evaluation'&#93;, number of patients = 117, number of volumes = 120, homepage url = https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/

[MIDRC-RICORD-1B — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — Documented release year = 2021

[MIDRC-RICORD-1B — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — Documented licence = CC BY-NC 4.0, access type = TCIA download under stated file licence

[MIDRC-RICORD-1B](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — MIDRC-RICORD-1B denotes MIDRC-RICORD-1B. Catalogue spelling retained. This identifies the resource and does not certify a particular file revision.

[MIDRC-RICORD-1B - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — MIDRC-RICORD-1B archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-0be46f6a4349454d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8242)
- [src-a63fc4ffcf10de9c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L841)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, scale.

Identity evidence: [MIDRC-RICORD-1B](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/).

- Negative control evaluation · Negative thoracic CT + COVID-negative status · release task · ev-e43fb944ea9c052e

## Global screening

CT and X-ray · field evidence. MIDRC-RICORD-1B archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [MIDRC-RICORD-1B archive total](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — 117 Human subjects

- [Images (component)](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — 120 studies

- [Images (component)](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — 120 series

- [Images (component)](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — 21,220 images

- [Images (component)](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) — 117 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 100. First documented availability: unresolved.

Open core requirements: supervision, target_capabilities.

- Negative control evaluation (derived): Negative thoracic CT → COVID-negative status

## Chest CT screening

Thoracic Ct · partial · [1](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/)

Negative controls. The publication describes scans, the archive counts subjects.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Negative control evaluation | COVID-negative status | Unknown |


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
