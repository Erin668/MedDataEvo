# [AMOS22](../dataset-cards/r-ef8eca9ffb5a4bed.md) [↗](https://amos22.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ef8eca9ffb5a4bed | inferred |
| Dataset family id | f-72b7b849a5bb9a43 | inferred |
| Release year | 2022 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Abdomen | reported |
| Organ | Unknown | unknown |
| Reported condition | Multi-disease | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/MR | reported |
| Reported scale | 600 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Abdomen CT/MRI volume | verified_present |
| Output structure | 15 organ masks | verified_present |
| Sample representation | One abdominal volume (CT or MRI) + organ reference masks | verified_present |
| Annotation type | 15 organ masks | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://arxiv.org/abs/2206.08023 | verified_present |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes, Multimodal medical imaging (verified_present)
- Pixel-level or voxel-level masks (verified_present)
- Segmentation (verified_present)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [AMOS-MM](../dataset-cards/r-b7a00151d932b583.md) [↗](https://zenodo.org/records/10992155) | derived_from | [AMOS22](../dataset-cards/r-ef8eca9ffb5a4bed.md) [↗](https://amos22.grand-challenge.org/) | [The organizers explicitly extend AMOS with language tasks.](https://zenodo.org/records/10992155) — The organizers explicitly extend AMOS with language tasks. |

## Evidence

Latest verified release field: 2026-12-24

[AMOS22 — arxiv.org](https://arxiv.org/abs/2206.08023) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT', 'MRI'&#93;, anatomical region = &#91;'Abdomen'&#93;, input structure = Abdomen CT/MRI volume, output structure = 15 organ masks, annotation type = &#91;'15 organ masks'&#93;, annotation granularity = Voxel, original tasks = &#91;'Segmentation'&#93;, publication year = 2022, paper url = https://arxiv.org/abs/2206.08023

[AMOS22 study and segmentation protocol](https://arxiv.org/abs/2206.08023) — AMOS22 documents volumetric imaging with spatial segmentation targets. 15 organ masks.

[AMOS22 — Download announced 1 May 2022.](https://amos22.grand-challenge.org/) — Download announced 1 May 2022.

[AMOS22 — One annotated abdominal CT or MRI volume and its 15-organ reference. Modalities are alte](https://arxiv.org/abs/2206.08023) — One annotated abdominal CT or MRI volume and its 15-organ reference. Modalities are alternatives, not paired inputs.

- [src-2109c7ea105a809f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7666)
- [src-070019b37c65e533](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L805)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective, reuse.

Identity evidence: [AMOS22](https://arxiv.org/abs/2206.08023).

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2022.

All three primary criteria met.

- Segmentation (derived): Abdomen CT/MRI volume → 15 organ masks

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Multiple Modalities · partial · [1](https://arxiv.org/abs/2206.08023) [2](https://zenodo.org/records/10992155)

Original catalogue URL retained for version checks.

| Reported subset | Unit | Count |
|---|---|---|
| CT | scans | 500 |
| MRI | scans | 100 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Segmentation | 15 organ masks | Unknown |

- [Documented use](https://zenodo.org/records/10992155) — The organizers explicitly extend AMOS with language tasks.

[Methods and open questions](../docs/abdominal_ct_verification_report.md)
