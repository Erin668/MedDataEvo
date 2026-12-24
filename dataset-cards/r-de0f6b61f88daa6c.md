# [SUN-SEG](../dataset-cards/r-de0f6b61f88daa6c.md) [↗](https://github.com/GewelsJI/VPS)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-de0f6b61f88daa6c | inferred |
| Dataset family id | f-ee6180b017197f26 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Colon | reported |
| Organ | Unknown | unknown |
| Reported condition | Polyp | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 49.1k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | 158690 | verified_present |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Sequences | verified_present |
| Output structure | Polyp masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Polyp masks | verified_present |
| Annotation granularity | Pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg, Det, Cls | reported |
| Original tasks | Video polyp segmentation | verified_present |
| Subsequent tasks | Endo-FM — SUN-SEG in pretraining table. | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Noncommercial research and education | verified_present |
| Licence | Unknown | unknown |
| Paper url | https://doi.org/10.1007/s11633-022-1371-y | verified_present |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Medical videos (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Detection and localisation, Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [Endo-FM](../dataset-cards/r-32e745cd136e030f.md) [↗](https://github.com/med-air/Endo-FM) | derived_from | [SUN-SEG](../dataset-cards/r-de0f6b61f88daa6c.md) [↗](https://github.com/GewelsJI/VPS) | [SUN-SEG in pretraining table.](https://arxiv.org/pdf/2306.16741) — SUN-SEG in pretraining table. |

## Evidence

Latest verified release field: 2026-12-22

[SUN-SEG — github.com](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) — Source reports imaging modality: &#91;'Colonoscopy'&#93;, input structure: Sequences, anatomical region: &#91;'Colon'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Polyp masks'&#93;, annotation granularity: Pixel, output structure: Polyp masks, original tasks: &#91;'Video polyp segmentation'&#93;, disease: &#91;'Polyps'&#93;

[SUN-SEG — github.com](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) — Source reports number of frames: 158690

[SUN-SEG — github.com](https://github.com/GewelsJI/VPS) — Source reports access type: Noncommercial research and education

[Video Polyp Segmentation: A Deep Learning Perspective](https://doi.org/10.1007/s11633-022-1371-y) — Source reports publication year: 2022, paper url: https://doi.org/10.1007/s11633-022-1371-y

[SUN-SEG — arxiv.org](https://arxiv.org/pdf/2306.16741) — Source reports subsequent tasks: &#91;'Endo-FM — SUN-SEG in pretraining table.'&#93;

[SUN-SEG — github.com](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) — Source reports original data source: SUN

- [src-2836d6590ce9e7ba](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6034)
- [src-2ec01305a34d2b07](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L645)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Video polyp segmentation · Sequences + Polyp masks · release task · ev-3100e03eb6e5f324

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Video polyp segmentation (derived): Sequences → Polyp masks

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) [2](https://github.com/GewelsJI/VPS) [3](https://doi.org/10.1007/s11633-022-1371-y) [4](https://arxiv.org/pdf/2306.16741)

Positive and negative frame counts partition one collection. Clip totals withheld.

| Reported subset | Unit | Count |
|---|---|---|
| Positive | frames | 49136 |
| Negative | frames | 109554 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Video polyp segmentation | Polyp masks | Unknown |

- [Documented use](https://arxiv.org/pdf/2306.16741) — Endo-FM — SUN-SEG in pretraining table.
- [SUN](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) — Video polyp annotations.

[Methods and open questions](../docs/endoscopy_verification_report.md)
