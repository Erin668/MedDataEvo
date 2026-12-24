# [Pulmonary Chest X-Ray Seg](../dataset-cards/r-c712cef6bf196ff4.md) [↗](https://tianchi.aliyun.com/dataset/dataDetail?dataId=94377)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c712cef6bf196ff4 | inferred |
| Dataset family id | f-a92208b96dcb7136 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | X-Ray | reported |
| Reported scale | 800 | reported |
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
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | requires_manual_review | inferred |
| Review notes | Incomplete axis coverage; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

- [src-7d0d256d5d013561](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1842)
- [src-590d9e6817cd4f2d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L318)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

CT and X-ray · component only. The linked page returned no usable descriptive text. Check the archive or author publication. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · F · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, original_tasks, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest X-ray screening

Mixed Collection · component_only · [1](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf)

Reference counts only. Mirror or segmentation subset identity and mask coverage remain unresolved.

[Shenzhen reference cohort](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf) — frontal_images 662, normal 326, tuberculosis 336

- [related view](r-c5dc89cd4cb470b6.md) — Possible Shenzhen mirror. Name alone cannot establish identity. [Source](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf)

[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)
