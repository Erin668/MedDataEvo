# [Kvasir-SEG](../dataset-cards/r-4e45f0eab6a0c9ff.md) [↗](https://tianchi.aliyun.com/dataset/dataDetail?dataId=84385)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-4e45f0eab6a0c9ff | inferred |
| Dataset family id | f-f2cad6d65f3612a4 | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Bowel | reported |
| Organ | Unknown | unknown |
| Reported condition | NA | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 8k | reported |
| Number of patients | Unknown | unknown |
| Number of images | 1000 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Images | verified_present |
| Output structure | Polyp masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Polyp masks | verified_present |
| Annotation granularity | Pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Polyp segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Polyp subset of Kvasir v2 with masks. Parent edition unspecified in import. | verified_present |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://doi.org/10.1007/978-3-030-37734-2_37 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [Kvasir-SEG](../dataset-cards/r-4e45f0eab6a0c9ff.md) [↗](https://tianchi.aliyun.com/dataset/dataDetail?dataId=84385) | derived_from | [Kavsir](../dataset-cards/r-c82c7fa161c9ba89.md) [↗](https://datasets.simula.no/kvasir/) | [Polyp subset of Kvasir v2 with masks. Parent edition unspecified in import.](https://datasets.simula.no/kvasir-seg/) — Polyp subset of Kvasir v2 with masks. Parent edition unspecified in import. |

## Evidence

Latest verified release field: 2026-12-22

[Kvasir-SEG — datasets.simula.no](https://datasets.simula.no/kvasir-seg/) — Source reports imaging modality: &#91;'Colonoscopy'&#93;, input structure: Images, anatomical region: &#91;'Colon'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Polyp masks'&#93;, annotation granularity: Pixel, output structure: Polyp masks, original tasks: &#91;'Polyp segmentation'&#93;, disease: &#91;'Polyps'&#93;

[Kvasir-SEG — datasets.simula.no](https://datasets.simula.no/kvasir-seg/) — Source reports number of images: 1000

[Kvasir-SEG: A Segmented Polyp Dataset](https://doi.org/10.1007/978-3-030-37734-2_37) — Source reports publication year: 2019, paper url: https://doi.org/10.1007/978-3-030-37734-2_37

[Kvasir-SEG — datasets.simula.no](https://datasets.simula.no/kvasir-seg/) — Polyp subset of Kvasir v2 with masks. Parent edition unspecified in import.

[Kvasir-SEG — datasets.simula.no](https://datasets.simula.no/kvasir-seg/) — Source reports original data source: Kvasir v2

- [src-0c64bf66ad570b8e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5954)
- [src-38a026ed5e3720ce](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L640)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Polyp segmentation · Images + Polyp masks · release task · ev-5b10db30a5e27ab2

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Polyp segmentation (derived): Images → Polyp masks

## Endoscopy screening

Endoscopy · partial · [1](https://datasets.simula.no/kvasir-seg/) [2](https://doi.org/10.1007/978-3-030-37734-2_37)

Manual delineations of Kvasir polyps.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Polyp segmentation | Polyp masks | Unknown |

- [derived_from](r-c82c7fa161c9ba89.md) — Polyp subset of Kvasir v2 with masks. Parent edition unspecified in import. [Source](https://datasets.simula.no/kvasir-seg/)

[Methods and open questions](../docs/endoscopy_verification_report.md)
