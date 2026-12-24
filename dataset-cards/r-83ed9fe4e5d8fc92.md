# [MATCH](../dataset-cards/r-83ed9fe4e5d8fc92.md) [↗](https://www.aapm.org/GrandChallenge/MATCH/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-83ed9fe4e5d8fc92 | inferred |
| Dataset family id | f-0c748b26996bf781 | inferred |
| Release year | 2021 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Lung | reported |
| Organ | Lung | inferred |
| Reported condition | Lung cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT/X-RAY | reported |
| Reported scale | 9 | reported |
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
| Reported task | Loc/Trk | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | requires_manual_review | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Detection and localisation (inferred)

## Lineage

No verified edge recorded.

## Evidence

- [src-9eed514349e8d64b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L10562)
- [src-639d6adf40abd105](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L986)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

CT and X-ray · component only. The landing page did not establish the required edition-specific fields. Check the paper and release manifest. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · F · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, original_tasks, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest X-ray screening

Phantom · component_only · [1](https://aapm.org/GrandChallenge/MATCH/)

Phantom projection data are outside the diagnostic film denominator.

[Markerless tracking](https://aapm.org/GrandChallenge/MATCH/) — modality kV X-ray and CT


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Chest CT screening

Review Queue · unresolved · Source not established

Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Excluded · Source not established

Imported target outside abdominal CT.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
