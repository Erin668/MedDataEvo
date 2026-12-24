# [ERS](../dataset-cards/r-c571b0bedd3b87ea.md) [↗](https://cvlab.eti.pg.gda.pl/publications/endoscopy-dataset)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c571b0bedd3b87ea | inferred |
| Dataset family id | f-d97bc56c659e00ac | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Gastrointestinal | reported |
| Organ | Unknown | unknown |
| Reported condition | Abnormality | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 1520 | reported |
| Number of patients | 1135 | verified_present |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | 1520 | verified_present |
| Number of qa pairs | Unknown | unknown |
| Input structure | Frames | verified_present |
| Output structure | Finding labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Finding labels | verified_present |
| Annotation granularity | Frame | verified_present |
| Reported label | True | reported |
| Reported task | Cls, Seg | reported |
| Original tasks | Finding classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Research by request | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Medical videos (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[ERS — cvlab.eti.pg.gda.pl](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) — Source reports imaging modality: &#91;'Flexible endoscopy', 'Capsule endoscopy'&#93;, input structure: Frames, anatomical region: &#91;'Gastrointestinal tract'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Finding labels'&#93;, annotation granularity: Frame, output structure: Finding labels, original tasks: &#91;'Finding classification'&#93;

[ERS — cvlab.eti.pg.gda.pl](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) — Source reports number of videos: 1520, number of patients: 1135

[ERS — cvlab.eti.pg.gda.pl](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) — Source reports access type: Research by request

[ERS — cvlab.eti.pg.gda.pl](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) — Source reports number of annotators: 3

[ERS — cvlab.eti.pg.gda.pl](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) — Source reports original data source: Retrospective gastrointestinal endoscopy examinations

- [src-755a7794d9c226ba](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L18370)
- [src-256dfbddab847c9f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1543)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Finding classification · Frames + Finding labels · release task · ev-cb3acac657e04799

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Finding classification (derived): Frames → Finding labels

## Endoscopy screening

Endoscopy · partial · [1](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset)

Approximately 3600 precise and 22600 approximate masks in flexible and capsule video. Approximate neighboring labels differ from precise annotations.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Finding classification | Finding labels | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
