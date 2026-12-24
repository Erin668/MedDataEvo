# [SEG.A. 2023](../dataset-cards/r-8af6914ecf9db3a3.md) [↗](https://multicenteraorta.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-8af6914ecf9db3a3 | inferred |
| Dataset family id | f-0379381e8067b943 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Aorta | reported |
| Organ | Unknown | unknown |
| Reported condition | Aortic diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 56 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | CT angiography | verified_present |
| Output structure | Aortic mask | verified_present |
| Sample representation | CT angiography + Aortic mask | verified_present |
| Annotation type | Aortic mask | verified_present |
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

[Seg.A. 2023 - SEG.A.  - Segmentation of the Aorta - Grand Challenge](https://multicenteraorta.grand-challenge.org/) — Challenge segmentation target. No pooling across editions.

- [src-5e7605dbc33a4f57](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11458)
- [src-7f940205466576f7](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1042)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [SEG.A. 2023](https://multicenteraorta.grand-challenge.org/).

## Global screening

CT and X-ray · field evidence. Challenge segmentation target. No pooling across editions. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Segmentation (direct): CT angiography → Aortic mask

## Chest CT screening

Mixed Collection · component_only · [1](https://multicenteraorta.grand-challenge.org/multicenteraorta/)

Full thoracic coverage of individual angiograms is not confirmed.

[Aortic vessel tree](https://multicenteraorta.grand-challenge.org/multicenteraorta/) — modality CT angiography


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Review Queue · unresolved · Source not established

Abdominal CT series coverage, edition or primary evidence pending. See the original record.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
