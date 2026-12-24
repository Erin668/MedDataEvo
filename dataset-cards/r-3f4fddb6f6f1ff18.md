# [SD-128 / SD-198 / SD-260](../dataset-cards/r-3f4fddb6f6f1ff18.md) [↗](https://workshop2021.isic-archive.com)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-3f4fddb6f6f1ff18 | inferred |
| Dataset family id | f-86b8a44183970cf0 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Dermatology | verified_present |
| Reported anatomy | Skin | reported |
| Organ | Skin | verified_present |
| Reported condition | Fetal structure | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Dermoscopy | reported |
| Reported scale | 6.6k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Clinical photograph | verified_present |
| Output structure | Disease category | verified_present |
| Sample representation | Clinical photograph + Disease category | verified_present |
| Annotation type | Diagnostic category | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Skin disease recognition | verified_present |
| Subsequent tasks | Self-paced class balancing on SD-198 and SD-260 | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Author request for SD-198 and SD-260 | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared url; Separate counts below. The catalogue URL points to an unrelated workshop. No combined image total or inferred release date. The imported workshop URL cannot establish the release date.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (verified_present)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[SD-128 / SD-198 / SD-260 &#124; SD-198 was collected from DermQuest](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) — SD-198 was collected from DermQuest. SD-128 is its subset of classes with more than 20 images. Table 2 distinguishes the two benchmarks.

[SD-128 / SD-198 / SD-260 &#124; Authors provide a contact for SD-198 and SD-260](https://github.com/xpwu95/SPBL_Pytorch) — Authors provide a contact for SD-198 and SD-260.

[SD-128 / SD-198 / SD-260 &#124; Self-paced class balancing on SD-198 and SD-260](https://mmcheng.net/spbl/) — Self-paced class balancing on SD-198 and SD-260

- [src-ea64fc3efd8b1162](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L178)
- [src-0be443a9bb3b5791](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L162)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year.

- Skin disease recognition (direct): Clinical photograph → Disease category

## Dermatology review

Three named clinical disease benchmarks in one imported row. Separate counts below. The catalogue URL points to an unrelated workshop. No combined image total or inferred release date. The imported workshop URL cannot establish the release date.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| organ | Skin | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| medical specialty | Dermatology | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| imaging modality | Clinical photography | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| anatomical region | Skin | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| disease | Eczema, Acne, Cutaneous neoplasms | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| original tasks | Skin disease recognition | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| input structure | Clinical photograph | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| output structure | Disease category | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| sample representation | Clinical photograph + Disease category | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| annotation type | Diagnostic category | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| annotation granularity | Image | [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) |
| access type | Author request for SD-198 and SD-260 | [1](https://github.com/xpwu95/SPBL_Pytorch) |
| subsequent tasks | Self-paced class balancing on SD-198 and SD-260 | [1](https://mmcheng.net/spbl/) |

- [Source](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) SD-198 was collected from DermQuest. SD-128 is its subset of classes with more than 20 images. Table 2 distinguishes the two benchmarks. {"SD-128": {"images": 5619, "classes": 128, "publication_year": 2016, "subset_of": "SD-198"}, "SD-198": {"images": 6584, "classes": 198, "publication_year": 2016}}

- [Source](https://orca.cardiff.ac.uk/id/eprint/123154/1/self-paced-skin-TNNLS-postprint.pdf) The SPBL authors report a distinct SD-260 benchmark. No disjointness assumption. {"SD-260": {"images": 20600, "classes": 260}}

- [Source](https://mmcheng.net/spbl/) The author page dates the SPBL work and compares both benchmarks. {"SD260_publication_year": 2019}
