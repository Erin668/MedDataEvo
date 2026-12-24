# [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) [↗](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-6d9bbbcaf22562b8 | inferred |
| Dataset family id | f-3cad3c4cdc0a2a24 | inferred |
| Release year | 2020 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Chest | reported |
| Organ | Unknown | unknown |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 13 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | LIDC scans and digital reference objects | verified_present |
| Output structure | Cross-software feature measurements | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Cross-software feature measurements | verified_present |
| Annotation granularity | Volume of interest | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Radiomic feature agreement | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Ten LIDC scans in feature standardization | verified_present |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) [↗](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) | derived_from | [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) [↗](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | [Ten patient scans used in the QIN experiment](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten patient scans used in the QIN experiment |
| [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) [↗](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) | derived_from | [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) [↗](https://www.cancerimagingarchive.net/collection/lidc-idri/) | [Ten LIDC scans in feature standardization](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten LIDC scans in feature standardization |

## Evidence

Latest verified release field: 2026-12-24

[Radiomic-Feature-Standards — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT', 'Computational phantom'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = LIDC scans and digital reference objects, output structure = Cross-software feature measurements, annotation type = &#91;'Cross-software feature measurements'&#93;, annotation granularity = Volume of interest, original tasks = &#91;'Radiomic feature agreement'&#93;

[Radiomic-Feature-Standards — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Documented release year = 2020

[Radiomic-Feature-Standards — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten patient scans used in the QIN experiment

[Radiomic-Feature-Standards — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Ten LIDC scans in feature standardization

[Radiomic-Feature-Standards — www.cancerimagingarchive.net](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — Documented original data source = LIDC-IDRI via QIN and digital reference objects

[RADIOMIC-FEATURE-STANDARDS - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — RADIOMIC-FEATURE-STANDARDS archive. Human, Computational Phantom. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-71930d1e3145a215](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11314)
- [src-df1632d4b2ee9c09](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1033)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: representation, reuse.

Identity evidence: [Radiomic-Feature-Standards](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/).

- Radiomic feature agreement · LIDC scans and digital reference objects + Cross-software feature measurements · release task · ev-26679be63bc0f906

## Global screening

CT and X-ray · field evidence. RADIOMIC-FEATURE-STANDARDS archive. Human, Computational Phantom. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [RADIOMIC-FEATURE-STANDARDS archive total](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — 13 Human, Computational Phantom entries

- [Patient Dataset Results (component)](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — 10 subjects

- [Harmonized GLCM Entropy Results (component)](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) — 10 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 100. First documented availability: unresolved.

Open core requirements: supervision, target_capabilities.

- Radiomic feature agreement (derived): LIDC scans and digital reference objects → Cross-software feature measurements

## Chest CT screening

Specialized Ct · partial · [1](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)

| Reported subset | Unit | Count |
|---|---|---|
| LIDC cases previously used by QIN | scans | 10 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Radiomic feature agreement | Cross-software feature measurements | Unknown |

- [derived_from](r-76247babc4cf6acc.md) — Ten patient scans used in the QIN experiment [Source](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)
- [derived_from](r-8a5741c21124e3ac.md) — Ten LIDC scans in feature standardization [Source](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
