# [ACNS0332](../dataset-cards/r-b8dc0a5e7afe0a13.md) [↗](https://www.cancerimagingarchive.net/collection/acns0332/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-b8dc0a5e7afe0a13 | inferred |
| Dataset family id | f-9df72d71768d6d17 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain/Spine | reported |
| Organ | Unknown | unknown |
| Reported condition | Brain cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/MR | reported |
| Reported scale | 85 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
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

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[ACNS0332 - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/acns0332/) — Source-specific archive or analysis population. No cross-study deduplication.

- [src-281a40a4ae26c0ed](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9938)
- [src-6e2d4cb19a618c43](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L947)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

Identity evidence: [ACNS0332](https://www.cancerimagingarchive.net/collection/acns0332/).

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: input_structure, original_tasks, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Excluded · Source not established

Imported target is non-thoracic or phantom-only. No clinical chest cohort counted.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Multiple Modalities · partial · [1](https://www.cancerimagingarchive.net/collection/acns0332/)

Source-specific archive or analysis population. No cross-study deduplication.

| Reported subset | Unit | Count |
|---|---|---|
| Reported cohort | subjects | 85 |

- [Documented use](https://www.cancerimagingarchive.net/analysis-result/acns0332-tumor-annotations/) — ACNS0332-Tumor-Annotations — The archive identifies the parent collection. Exact overlap remains unresolved.

[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
