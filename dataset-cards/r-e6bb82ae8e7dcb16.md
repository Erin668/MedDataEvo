# [MoNuSAC2020](../dataset-cards/r-e6bb82ae8e7dcb16.md) [↗](https://monusac-2020.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-e6bb82ae8e7dcb16 | inferred |
| Dataset family id | f-42eee82dfb30c262 | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Lung, Prostate, | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 914 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Histology image | verified_present |
| Output structure | instance masks, cell classes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | instance masks, cell classes | verified_present |
| Annotation granularity | Pixel, Cell | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Nucleus segmentation, Nucleus classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://doi.org/10.1109/tmi.2021.3085712 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[MoNuSAC2020 — monusac-2020.grand-challenge.org](https://monusac-2020.grand-challenge.org/) — Epithelial cells, lymphocytes, macrophages and neutrophils.

[MoNuSAC2020: A Multi-Organ Nuclei Segmentation and Classification Challenge](https://doi.org/10.1109/tmi.2021.3085712) — Crossref published date of the associated paper. Separate from archive publication.

[MoNuSAC2020 — monusac-2020.grand-challenge.org](https://monusac-2020.grand-challenge.org/Data/) — Training data page lists four organs and XML contours.

[MoNuSAC2020 — monusac-2020.grand-challenge.org](https://monusac-2020.grand-challenge.org/) — Public project or dataset documentation.

- [src-74f8677e1d209ea6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L3698)
- [src-6e36b86145e03620](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L473)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Nucleus classification · Histology image + cell classes · release task · ev-ed23f97b95ead2ba
- Nucleus segmentation · Histology image + instance masks · release task · ev-ed23f97b95ead2ba

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Nucleus classification (derived): Histology image → cell classes

- Nucleus segmentation (derived): Histology image → instance masks

## Pathology screening

Pathology · partial · [1](https://monusac-2020.grand-challenge.org/) [2](https://doi.org/10.1109/tmi.2021.3085712) [3](https://monusac-2020.grand-challenge.org/Data/)

Epithelial cells, lymphocytes, macrophages and neutrophils.

[MoNuSAC training data](https://monusac-2020.grand-challenge.org/Data/) — nuclear_boundaries 31000

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Nucleus segmentation | instance masks | Unknown |
| Nucleus classification | cell classes | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
