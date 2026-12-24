# [BIMCV-R](../dataset-cards/r-ba61cb0b55f85ba8.md) [↗](https://huggingface.co/datasets/cyd0806/BIMCV-R)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ba61cb0b55f85ba8 | inferred |
| Dataset family id | f-d8acc4190af44b48 | inferred |
| Release year | 2024 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Thoracic | reported |
| Organ | Unknown | unknown |
| Reported condition | Multiple diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 8069 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | True | reported |
| Reported task | Rec | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | requires_manual_review | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Other or unknown objectives (inferred)

## Lineage

No verified edge recorded.

## Evidence

- [src-a358b4f6011b2d22](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L11634)
- [src-481fd0884be13db8](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1053)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

CT and X-ray · component only. The landing page did not establish the required edition-specific fields. Check the paper and release manifest. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · F · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, original_tasks, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Mixed Collection · component_only · [1](https://huggingface.co/datasets/cyd0806/BIMCV-R)

The report pairs are confirmed. Exact thoracic coverage is unresolved.

[BIMCV-R](https://huggingface.co/datasets/cyd0806/BIMCV-R) — modality CT

| Reported subset | Unit | Count |
|---|---|---|
| Paired reports, whole release | series | 8069 |


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Review Queue · unresolved · Source not established

Abdominal CT series coverage, edition or primary evidence pending. See the original record.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
