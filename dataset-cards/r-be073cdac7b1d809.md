# [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) [↗](https://challenge.isic-archive.com/landing/2016/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-be073cdac7b1d809 | inferred |
| Dataset family id | f-isic-challenges | verified_present |
| Release year | 2016 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Dermatology | verified_present |
| Reported anatomy | Skin | reported |
| Organ | Skin | verified_present |
| Reported condition | Skin lesion | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Dermoscopy | reported |
| Reported scale | 1.3k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Track-specific dermoscopic image inputs | verified_present |
| Output structure | Binary lesion mask / Globule and streak indicators / Globule and streak masks / Malignancy label | verified_present |
| Sample representation | Dermoscopic image + Binary lesion mask &#124; Dermoscopic image + Superpixels + Globule and streak indicators &#124; Dermoscopic image + Globule and streak masks &#124; Dermoscopic image + Malignancy label &#124; Dermoscopic image + Lesion mask + Malignancy label | verified_present |
| Annotation type | Binary lesion mask, Globule and streak indicators, Globule and streak masks, Malignancy label | verified_present |
| Annotation granularity | Pixel, Superpixel, Image | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Lesion segmentation, Dermoscopic feature localization, Dermoscopic feature segmentation, Disease classification, Mask-assisted disease classification | verified_present |
| Subsequent tasks | Comparison of segmentation datasets and source overlap in IMA++ figure 5 | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public challenge files; ground truth availability varies | verified_present |
| Licence | CC0 | verified_present |
| Paper url | https://arxiv.org/abs/1605.01397 | verified_present |
| Verification status | partial | inferred |
| Review notes | No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (verified_present)
- Pixel-level or voxel-level masks, Image-level or sample-level labels (verified_present)
- Classification and recognition, Detection and localisation, Segmentation (verified_present)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [ISIC17](../dataset-cards/r-bd2df1377d736f92.md) [↗](https://challenge.isic-archive.com/landing/2017/) | overlaps_with | [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) [↗](https://challenge.isic-archive.com/landing/2016/) | [Different challenge protocols](https://challenge.isic-archive.com/data/) — Exact identifier intersections measured from public CSVs; see the partition audit. |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) [↗](https://challenge.isic-archive.com/landing/2019/) | overlaps_with | [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) [↗](https://challenge.isic-archive.com/landing/2016/) | [Different challenge protocols](https://challenge.isic-archive.com/data/) — Exact identifier intersections measured from public CSVs; see the partition audit. |

## Evidence

Latest verified release field: 2026-12-24

[ISIC16 &#124; Annual download table](https://challenge.isic-archive.com/data/) — Annual download table. Ground truth files, metadata, shared inputs and terms are scoped by track. See task-specific sources in the dermatology ledger for protocols.

[ISIC16 &#124; Challenge reference](https://arxiv.org/abs/1605.01397) — Challenge reference. The publication date is distinct from the edition year.

[ISIC16 &#124; Comparison of segmentation datasets and source overlap in IMA++ figure 5](https://arxiv.org/pdf/2512.21472) — Comparison of segmentation datasets and source overlap in IMA++ figure 5

[ISIC 2016 Challenge](https://challenge.isic-archive.com/data/) — ISIC16 denotes ISIC 2016 Challenge. Catalogue spelling retained. This identifies the resource and does not certify a particular file revision.

- [src-21e4ab6009cf6d9e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L34)
- [src-17601576d78ca9e4](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L153)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective, reuse.

Identity evidence: [ISIC16](https://challenge.isic-archive.com/data/).

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: unresolved.

All three primary criteria met.

- Dermoscopic feature localization (direct): Dermoscopic image + Superpixels → Globule and streak indicators

- Dermoscopic feature segmentation (direct): Dermoscopic image → Globule and streak masks

- Disease classification (direct): Dermoscopic image → Malignancy label

- Lesion segmentation (direct): Dermoscopic image → Binary lesion mask

- Mask-assisted disease classification (direct): Dermoscopic image + Lesion mask → Malignancy label

## Dermatology review

ISIC 2016 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2016 | [1](https://challenge.isic-archive.com/data/) |
| organ | Skin | [1](https://challenge.isic-archive.com/data/) |
| medical specialty | Dermatology | [1](https://challenge.isic-archive.com/data/) |
| imaging modality | Dermoscopy | [1](https://challenge.isic-archive.com/data/) |
| anatomical region | Skin | [1](https://challenge.isic-archive.com/data/) |
| disease | Melanoma, Melanocytic nevus | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| original tasks | Lesion segmentation, Dermoscopic feature localization, Dermoscopic feature segmentation, Disease classification, Mask-assisted disease classification | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| input structure | Track-specific dermoscopic image inputs | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| output structure | Binary lesion mask / Globule and streak indicators / Globule and streak masks / Malignancy label | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| sample representation | Dermoscopic image + Binary lesion mask &#124; Dermoscopic image + Superpixels + Globule and streak indicators &#124; Dermoscopic image + Globule and streak masks &#124; Dermoscopic image + Malignancy label &#124; Dermoscopic image + Lesion mask + Malignancy label | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| annotation type | Binary lesion mask, Globule and streak indicators, Globule and streak masks, Malignancy label | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| annotation granularity | Pixel, Superpixel, Image | [1](https://arxiv.org/abs/1605.01397) [2](https://challenge.isic-archive.com/data/) |
| access type | Public challenge files; ground truth availability varies | [1](https://challenge.isic-archive.com/data/) |
| licence | CC0 | [1](https://challenge.isic-archive.com/data/) |
| homepage url | https://challenge.isic-archive.com/landing/2016/ | [1](https://challenge.isic-archive.com/data/) |
| paper url | https://arxiv.org/abs/1605.01397 | [1](https://arxiv.org/abs/1605.01397) |
| publication year | 2016 | [1](https://arxiv.org/abs/1605.01397) |
| subsequent tasks | Comparison of segmentation datasets and source overlap in IMA++ figure 5 | [1](https://arxiv.org/pdf/2512.21472) |

- [Source](https://challenge.isic-archive.com/landing/2016/) Official challenge edition and task description. {"challenge_year": 2016}

- [Source](https://arxiv.org/pdf/1605.01397) Task definitions and train, validation where applicable, and test partitions. {"task_codes": &#91;"1", "2", "2B", "3", "3B"&#93;}

- [Source](https://challenge.isic-archive.com/data/) Track denominators describe challenge images, not independent clinical observations. {"no_additive_total": true}

- [Source](https://pubmed.ncbi.nlm.nih.gov/34852988/) A separate analysis found duplicates within and across ISIC editions. This check does not assert a patient match. {"subsequent_analysis": "Cross-edition duplicate audit"}

### Official evaluation tracks


| Pool / track | Task | Input | Output | Train | Val | Test | Training annotations | Terms |
|---|---|---|---|---|---|---|---|---|
| [16-main / 1](https://challenge.isic-archive.com/data/) | [Lesion segmentation](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Binary lesion mask | 900 | — | 379 | 900 masks | CC0 |
| [16-features / 2](https://challenge.isic-archive.com/data/) | [Dermoscopic feature localization](https://arxiv.org/pdf/1605.01397) | Dermoscopic image + Superpixels | Globule and streak indicators | 807 | — | 335 | 807 feature files | CC0 |
| [16-features / 2B](https://challenge.isic-archive.com/data/) | [Dermoscopic feature segmentation](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Globule and streak masks | 807 | — | 335 | 1614 masks | CC0 |
| [16-main / 3](https://challenge.isic-archive.com/data/) | [Disease classification](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Malignancy label | 900 | — | 379 | 900 labels | CC0 |
| [16-main / 3B](https://challenge.isic-archive.com/data/) | [Mask-assisted disease classification](https://arxiv.org/pdf/1605.01397) | Dermoscopic image + Lesion mask | Malignancy label | 900 | — | 379 | 900 labels | CC0 |
