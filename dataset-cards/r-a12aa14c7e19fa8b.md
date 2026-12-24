# [TUPAC](../dataset-cards/r-a12aa14c7e19fa8b.md) [↗](https://tupac.grand-challenge.org/TUPAC/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-a12aa14c7e19fa8b | inferred |
| Dataset family id | f-16d9761dbdecec72 | inferred |
| Release year | 2015 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Breast Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 573 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Whole-slide image | verified_present |
| Output structure | proliferation score, cell locations | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | proliferation score, cell locations | verified_present |
| Annotation granularity | Object | verified_present |
| Reported label | True | reported |
| Reported task | Reg | reported |
| Original tasks | Proliferation assessment, Mitotic figure detection | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[TUPAC — tupac.grand-challenge.org](https://tupac.grand-challenge.org/TUPAC/) — Documented imaging_modality, input_structure, medical_specialty, anatomical_region, disease, original_tasks, annotation_type, output_structure, annotation_granularity

- [src-5d5780fb78bc7130](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4514)
- [src-d89b9789a5e30a49](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L524)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Mitotic figure detection · Whole-slide image + cell locations · release task · ev-c3a521725376be08
- Proliferation assessment · Whole-slide image + proliferation score · release task · ev-c3a521725376be08

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Mitotic figure detection (derived): Whole-slide image → cell locations

- Proliferation assessment (derived): Whole-slide image → proliferation score

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://tupac.grand-challenge.org/TUPAC/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Proliferation assessment | proliferation score | Unknown |
| Mitotic figure detection | cell locations | Unknown |


[Methods and open questions](../docs/pathology_verification_report.md)
