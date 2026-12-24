# [MIDRC-RICORD-1c](../dataset-cards/r-e0b0ac20e2d0fa0c.md) [↗](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-e0b0ac20e2d0fa0c | inferred |
| Dataset family id | f-10f1bd3ea1fc554c | inferred |
| Release year | 2021 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 1.3k | reported |
| Number of patients | 361 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Digital or computed radiograph | verified_present |
| Output structure | Diagnostic annotations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Diagnostic annotations | verified_present |
| Annotation granularity | Study | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | COVID-19 assessment | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public subject to licence | verified_present |
| Licence | CC BY-NC 4.0 | verified_present |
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

Latest verified release field: 2026-12-24

[MIDRC-RICORD-1c — wiki.cancerimagingarchive.net](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest radiography'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Digital or computed radiograph, output structure = Diagnostic annotations, annotation type = &#91;'Diagnostic annotations'&#93;, annotation granularity = Study, original tasks = &#91;'COVID-19 assessment'&#93;, number of patients = 361, disease = &#91;'COVID-19'&#93;

[MIDRC-RICORD-1c — wiki.cancerimagingarchive.net](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) — Documented release year = 2021

[MIDRC-RICORD-1c — wiki.cancerimagingarchive.net](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) — Documented licence = CC BY-NC 4.0, access type = Public subject to licence

[MIDRC-RICORD-1c — TCIA identifies the RICORD-1c collection.](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) — TCIA identifies the RICORD-1c collection.

- [src-9fa8cbb3e6678bc1](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1778)
- [src-b52bbaa68e663407](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L314)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: scale.

Identity evidence: [MIDRC-RICORD-1c](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281).

- COVID-19 assessment · Alternative inputs or conditional labels · release task · ev-8e9639bcc644e975

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: sample_representation or complete task bindings, supervision, target_capabilities.

- COVID-19 assessment (unknown): Alternative inputs or conditional labels

## Chest X-ray screening

Chest Radiography · partial · [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281)

TCIA release table distinguishes 998 studies and 1257 DICOM images. Challenge descriptions may round to 1000.

| Reported subset | Unit | Count |
|---|---|---|
| TCIA release | studies | 998 |
| DICOM table | images | 1257 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| COVID-19 assessment | Diagnostic annotations | Unknown |


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
