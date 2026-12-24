# [BCI](../dataset-cards/r-dfa5eb9d5d2dac92.md) [↗](https://bci.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-dfa5eb9d5d2dac92 | inferred |
| Dataset family id | f-7cd39fc663982a7a | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Breast | reported |
| Organ | Breast | inferred |
| Reported condition | Lesion | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 4.9k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 9746 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | H&E image | verified_present |
| Output structure | paired target image | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | paired target image | verified_present |
| Annotation granularity | Pair | verified_present |
| Reported label | True | reported |
| Reported task | Gen | reported |
| Original tasks | Immunohistochemical stain generation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[BCI — bci.grand-challenge.org](https://bci.grand-challenge.org/) — 3896 training and 977 test pairs. H&E input and HER2 IHC target.

- [src-a088e62b5f1fee82](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4050)
- [src-2c5a94d376648136](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L495)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Immunohistochemical stain generation · H&E image + paired target image · 4873 pairs · ev-9bed21534aef7842

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Immunohistochemical stain generation (derived): H&E image → paired target image

## Pathology screening

Pathology · partial · [1](https://bci.grand-challenge.org/)

3896 training and 977 test pairs. H&E input and HER2 IHC target.

| Reported subset | Unit | Count |
|---|---|---|
| Training | pairs | 3896 |
| Test | pairs | 977 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Immunohistochemical stain generation | paired target image | 4873 pairs |


[Methods and open questions](../docs/pathology_verification_report.md)
