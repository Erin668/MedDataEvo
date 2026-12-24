# [DICOM-Glioma-SEG](../dataset-cards/r-be3bea66e40757ba.md) [↗](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-be3bea66e40757ba | inferred |
| Dataset family id | f-cfd41ec099c91bd3 | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Brain cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 167 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Atlas-space NIfTI labels | verified_present |
| Output structure | Patient-space segmentations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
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

Latest verified release field: 2026-12-24

[DICOM-GLIOMA-SEG - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — The transformation restores patient orientation and resolution.

- [src-5d35cd8de8f3b939](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L15234)
- [src-08c9865f64c401eb](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1291)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

Identity evidence: [DICOM-Glioma-SEG](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/).

- Task unresolved · No common active claim for task and structures · release task · ev-c886aa4c2d670efc

## Global screening

MRI · field evidence. DICOM-GLIOMA-SEG archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [DICOM-GLIOMA-SEG archive total](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 167 Human subjects

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 168 studies

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 1,304 series

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 1,304 images

- [Segmentations (component)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 167 subjects

- [DCMQI Metadata (component)](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) — 102 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: original_tasks, sample_representation or complete task bindings, supervision, target_capabilities.

## Brain MRI screening

Brain Mri · partial · [1](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/)

The transformation restores patient orientation and resolution. Year uses the archive version 1 date.

| Reported subset | Unit | Count |
|---|---|---|
| Reported cohort | subjects | 167 |

- [derived_from](r-e1007e75608c624f.md) — The archive identifies both preoperative analysis sets as sources of the DICOM conversions. [Source](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/)
- [derived_from](r-850fdab39ba5d432.md) — The archive identifies both preoperative analysis sets as sources of the DICOM conversions. [Source](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/)

[Methods and open questions](../docs/brain_mri_verification_report.md)
