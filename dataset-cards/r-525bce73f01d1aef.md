# [SKI10](../dataset-cards/r-525bce73f01d1aef.md) [↗](https://ski10.grand-challenge.org/Home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-525bce73f01d1aef | inferred |
| Dataset family id | f-a823a422c9116495 | inferred |
| Release year | 2010 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Bone, Cartilage | reported |
| Organ | Unknown | unknown |
| Reported condition | Osteoarthritis | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 150 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Knee MRI | verified_present |
| Output structure | Bone and cartilage masks | verified_present |
| Sample representation | Knee MRI + Bone and cartilage masks | verified_present |
| Annotation type | Bone and cartilage masks | verified_present |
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

[Home - SKI10 - Grand Challenge](https://ski10.grand-challenge.org/Home/) — SKI10 segmentation comparison.

- [src-fe0ab5f53f9695e1](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12402)
- [src-f33651b85995af99](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1114)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [SKI10](https://ski10.grand-challenge.org/Home/).

## Global screening

MRI · field evidence. SKI10 segmentation comparison. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Segmentation (direct): Knee MRI → Bone and cartilage masks

## Brain MRI screening

Excluded · Source not established

Imported target outside brain MRI.


[Methods and open questions](../docs/brain_mri_verification_report.md)
