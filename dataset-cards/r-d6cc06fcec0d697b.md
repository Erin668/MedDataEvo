# [AIDA-E_3](../dataset-cards/r-d6cc06fcec0d697b.md) [↗](https://aidasub-chromogastro.grand-challenge.org/home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-d6cc06fcec0d697b | inferred |
| Dataset family id | f-a9166140f4ee2e9f | inferred |
| Release year | 2015 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Stomach, Colon | reported |
| Organ | Unknown | unknown |
| Reported condition | Metaplasia, Dysplasia | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 88 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Images | verified_present |
| Output structure | Normal or abnormal regions | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Normal or abnormal regions | verified_present |
| Annotation granularity | Region | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Gastric tissue classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Challenge registration and download link | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[AIDA-E_3 — aidasub-chromogastro.grand-challenge.org](https://aidasub-chromogastro.grand-challenge.org/home/) — Source reports imaging modality: &#91;'Chromoendoscopy'&#93;, input structure: Images, anatomical region: &#91;'Stomach'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Normal or abnormal regions'&#93;, annotation granularity: Region, output structure: Normal or abnormal regions, original tasks: &#91;'Gastric tissue classification'&#93;

[AIDA-E_3 — aidasub-chromogastro.grand-challenge.org](https://aidasub-chromogastro.grand-challenge.org/home/) — Source reports access type: Challenge registration and download link

[AIDA-E_3 — aidasub-chromogastro.grand-challenge.org](https://aidasub-chromogastro.grand-challenge.org/home/) — Source reports disease: &#91;'Metaplasia', 'Dysplasia'&#93;

- [src-fc119de3005c11c5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5922)
- [src-1568164a21d20fde](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L638)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Gastric tissue classification · Images + Normal or abnormal regions · release task · ev-9a0683df25937bdd

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Gastric tissue classification (derived): Images → Normal or abnormal regions

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://aidasub-chromogastro.grand-challenge.org/home/)

Contrast-enhanced mucosal surface. First training release scheduled for November 2015.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Gastric tissue classification | Normal or abnormal regions | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
