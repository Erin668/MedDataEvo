# [HaN-Seg](../dataset-cards/r-ebae820a7a185ce0.md) [↗](https://han-seg2023.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ebae820a7a185ce0 | inferred |
| Dataset family id | f-dd8d846024282fe3 | inferred |
| Release year | 2023 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Head and Neck | reported |
| Organ | Unknown | unknown |
| Reported condition | Head and Neck Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/MR | reported |
| Reported scale | 42 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Head and neck CT and MRI | verified_present |
| Output structure | Organ-at-risk contours | verified_present |
| Sample representation | Head and neck CT and MRI + Organ-at-risk contours | verified_present |
| Annotation type | Organ-at-risk contours | verified_present |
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
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Closing Remarks - The Head and Neck Organ-at-Risk CT & MR Segmentation Challenge - Grand Challenge](https://han-seg2023.grand-challenge.org/) — Challenge segmentation target. No pooling across editions.

[HaN-Seg — Public version 1.0 dated 5 January.](https://zenodo.org/records/7442914) — Public version 1.0 dated 5 January.

- [src-520f99bc67c022ff](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8402)
- [src-89a89ddf92bd2466](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L851)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [HaN-Seg](https://han-seg2023.grand-challenge.org/).

## Global screening

CT and X-ray · field evidence. Challenge segmentation target. No pooling across editions. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2023.

All three primary criteria met.

- Segmentation (direct): Head and neck CT and MRI → Organ-at-risk contours

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Excluded · Source not established

No specific brain MRI component established in the imported indication.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
