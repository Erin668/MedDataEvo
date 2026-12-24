# [MitoEM](../dataset-cards/r-1ffb6b0390e5d7ae.md) [↗](https://mitoem.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-1ffb6b0390e5d7ae | inferred |
| Dataset family id | f-c66f0a30f835a2b0 | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Mitochondrial ultrastructure | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | 3D MICROSCOPY | reported |
| Reported scale | 2 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Electron microscopy image | verified_present |
| Output structure | instance masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | instance masks | verified_present |
| Annotation granularity | Pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Mitochondrial segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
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

Latest verified release field: 2026-12-22

[MitoEM — mitoem.grand-challenge.org](https://mitoem.grand-challenge.org/) — Research microscopy.

- [src-ad46d44f54674961](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L16850)
- [src-e0f998280c2330e3](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1431)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Mitochondrial segmentation · Electron microscopy image + instance masks · release task · ev-311f8802a2b4f30a

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Mitochondrial segmentation (derived): Electron microscopy image → instance masks

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Pathology screening

Adjacent · partial · [1](https://mitoem.grand-challenge.org/)

Research microscopy.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Mitochondrial segmentation | instance masks | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
