# [RSNA Intracranial Hemorrhage Detection](../dataset-cards/r-db1ba9faf4d3cd1e.md) [↗](https://mira.rsna.org/dataset/1)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-db1ba9faf4d3cd1e | inferred |
| Dataset family id | f-777aefb330e16733 | inferred |
| Release year | 2019 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Intracranial Hemorrhage | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 874k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Brain CT | verified_present |
| Output structure | Acute haemorrhage presence and subtype | verified_present |
| Sample representation | Brain CT + Acute haemorrhage presence and subtype | verified_present |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Loc | reported |
| Original tasks | Detection, Classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://pubs.rsna.org/doi/10.1148/ryai.2020190211 | verified_present |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[RSNA Intracranial Hemorrhage Detection study or documentation](https://mira.rsna.org/dataset/1) — RSNA resource lists the data publication and describes volunteer radiologist annotations.

[RSNA Intracranial Hemorrhage Detection — Acute haemorrhage presence and subtype classification. No spatial annotation asserted.](https://mira.rsna.org/dataset/1) — Acute haemorrhage presence and subtype classification. No spatial annotation asserted.

[RSNA Intracranial Hemorrhage Detection — RSNA launch notice confirms the first data wave on September 3.](https://www.rsna.org/news/2019/september/2019-ai-challenge-launch) — RSNA launch notice confirms the first data wave on September 3.

- [src-e0738e44749776f6](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L738)
- [src-0b407bfb22fb8c1f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L236)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective.

Identity evidence: [RSNA Intracranial Hemorrhage Detection](https://mira.rsna.org/dataset/1).

## Global screening

CT and X-ray · field evidence. RSNA resource lists the data publication and describes volunteer radiologist annotations. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2019.

All three primary criteria met.

- Classification (derived): Brain CT → Haemorrhage subtype

- Detection (derived): Brain CT → Acute haemorrhage presence

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
