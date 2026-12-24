# [DeepLesion](../dataset-cards/r-bd39d3adf1204f8d.md) [↗](https://nihcc.app.box.com/v/DeepLesion)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-bd39d3adf1204f8d | inferred |
| Dataset family id | f-4200a3b211c297fe | inferred |
| Release year | 2018 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Bone, Abdomen, Mediastinum, Liver, Lung, Kidney... | reported |
| Organ | Unknown | unknown |
| Reported condition | Various lesions | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 32735 | reported |
| Number of patients | 4427 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | CT slice | verified_present |
| Output structure | Lesion measurements | verified_present |
| Sample representation | CT slice + Lesion measurements | verified_present |
| Annotation type | Lesion measurements | verified_present |
| Annotation granularity | Lesion | verified_present |
| Reported label | True | reported |
| Reported task | Det | reported |
| Original tasks | Detection | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | https://pubmed.ncbi.nlm.nih.gov/30035154/ | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Detection and localisation (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[DeepLesion study or documentation](https://pubmed.ncbi.nlm.nih.gov/30035154/) — Radiologist bookmarks mined from clinical archives.

[DeepLesion — NIH release announcement dated 20 July.](https://www.nih.gov/news-events/news-releases/nih-clinical-center-releases-dataset-32000-ct-images) — NIH release announcement dated 20 July.

- [src-e09c019ff83e4d1d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7570)
- [src-ea3f108b460425f0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L799)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, objective, scale.

Identity evidence: [DeepLesion](https://pubmed.ncbi.nlm.nih.gov/30035154/).

## Global screening

CT and X-ray · field evidence. Radiologist bookmarks mined from clinical archives. [Methods](../docs/phase2_verification.md)

- [Original cohort](https://pubmed.ncbi.nlm.nih.gov/30035154/) — 32,735 lesions

- [Original cohort](https://pubmed.ncbi.nlm.nih.gov/30035154/) — 32,120 slices

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 101. First documented availability: 2018.

Open core requirements: supervision.

- Detection (direct): CT slice → Lesion measurements

## Chest CT screening

Mixed Collection · component_only · [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/)

Lung nodules and other thoracic lesions occur among many sites.

[Universal lesion archive](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/) — modality CT


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Mixed Collection · component_only · [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/)

CT component only. Abdominal series count unresolved.

[Multiregion archive](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/) — modality CT


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
