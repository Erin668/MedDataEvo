# [LUNA16](../dataset-cards/r-aa8a2bf4eadd8659.md) [↗](https://luna16.grand-challenge.org/Data/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-aa8a2bf4eadd8659 | inferred |
| Dataset family id | f-cb9fce9b7a56acca | inferred |
| Release year | 2016 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 888 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | 888 | verified_present |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Selected CT volume or supplied candidate coordinates | verified_present |
| Output structure | Nodule centres and diameters;Candidate labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Nodule centres and diameters, Candidate labels | verified_present |
| Annotation granularity | Nodule and candidate | verified_present |
| Reported label | True | reported |
| Reported task | Det/Cls | reported |
| Original tasks | Nodule detection, False positive reduction | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Selection and reader agreement filtering for detection | verified_present |
| Access type | Public under attribution | verified_present |
| Licence | CC BY 4.0 | verified_present |
| Paper url | https://pubmed.ncbi.nlm.nih.gov/28732268/ | verified_present |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Detection and localisation (inferred)

## Lineage

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [LUNA16](../dataset-cards/r-aa8a2bf4eadd8659.md) [↗](https://luna16.grand-challenge.org/Data/) | derived_from | [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) [↗](https://www.cancerimagingarchive.net/collection/lidc-idri/) | [Selection and reader agreement filtering for detection](https://luna16.grand-challenge.org/Data/) — Selection and reader agreement filtering for detection |

## Evidence

Latest verified release field: 2026-12-23

[LUNA16 — luna16.grand-challenge.org](https://luna16.grand-challenge.org/Data/) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'Chest CT'&#93;, anatomical region = &#91;'Chest'&#93;, input structure = Selected CT volume or supplied candidate coordinates, output structure = Nodule centres and diameters;Candidate labels, annotation type = &#91;'Nodule centres and diameters', 'Candidate labels'&#93;, annotation granularity = Nodule and candidate, original tasks = &#91;'Nodule detection', 'False positive reduction'&#93;, number of volumes = 888, disease = &#91;'Pulmonary nodules'&#93;, homepage url = https://luna16.grand-challenge.org/Data/

[LUNA16 — luna16.grand-challenge.org](https://luna16.grand-challenge.org/Data/) — Documented original data source = LIDC-IDRI, licence = CC BY 4.0, access type = Public under attribution

[LUNA16 — pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/28732268/) — Documented publication year = 2017, paper url = https://pubmed.ncbi.nlm.nih.gov/28732268/

[LUNA16 — luna16.grand-challenge.org](https://luna16.grand-challenge.org/Data/) — Selection and reader agreement filtering for detection

- [src-90c896cc31b50199](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L8066)
- [src-3faa112c682d6ffd](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L830)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

- False positive reduction · Alternative inputs or conditional labels · release task · ev-6c15dc67df1f123e
- Nodule detection · Alternative inputs or conditional labels · release task · ev-6c15dc67df1f123e

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- False positive reduction (unknown): Alternative inputs or conditional labels

- Nodule detection (unknown): Alternative inputs or conditional labels

## Chest CT screening

Thoracic Ct · partial · [1](https://luna16.grand-challenge.org/Data/) [2](https://zenodo.org/records/3723295) [3](https://pubmed.ncbi.nlm.nih.gov/28732268/) [4](https://luna16.grand-challenge.org/program/)

Challenge standard requires at least three of four readers. A missed candidate cannot be recovered by candidate classification.

| Reported subset | Unit | Count |
|---|---|---|
| Reference standard | nodules | 1186 |
| Original list covering 1120 reference nodules | candidates | 551065 |
| Zenodo part 1 v3 deposit, not challenge inception | year | 2019 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Nodule detection | Nodule centres and diameters | 888 scans, 1186 reference nodules |
| False positive reduction | Candidate labels | Original supplied candidate list only, distinct from later revisions |

- [derived_from](r-8a5741c21124e3ac.md) — Selection and reader agreement filtering for detection [Source](https://luna16.grand-challenge.org/Data/)

[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
