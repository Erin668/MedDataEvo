# [EndoVis 2019-SWSA](../dataset-cards/r-7d8fc51f4ad2fb2d.md) [↗](https://endovissub-workflowandskill.grand-challenge.org/EndoVisSub-WorkflowAndSkill/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-7d8fc51f4ad2fb2d | inferred |
| Dataset family id | f-b58868ce03a2a453 | inferred |
| Release year | 2019 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Surgery | verified_present |
| Reported anatomy | Gallbladder | reported |
| Organ | Unknown | unknown |
| Reported condition | surgical phase, action, instrument | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 30 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Videos | verified_present |
| Output structure | Phase labels, Tool labels, Action labels, Skill scores | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Phase labels, Tool labels, Action labels, Skill scores | verified_present |
| Annotation granularity | Phase, frame and procedure | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Phase recognition, Tool presence detection, Action recognition, Skill assessment | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Medical videos (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[EndoVis 2019-SWSA — endovissub-workflowandskill.grand-challenge.org](https://endovissub-workflowandskill.grand-challenge.org/EndoVisSub-WorkflowAndSkill/) — Source reports imaging modality: &#91;'Laparoscopy'&#93;, input structure: Videos, anatomical region: &#91;'Gallbladder'&#93;, medical specialty: &#91;'Surgery'&#93;, annotation type: &#91;'Phase labels', 'Tool labels', 'Action labels', 'Skill scores'&#93;, annotation granularity: Phase, frame and procedure, output structure: Phase labels, Tool labels, Action labels, Skill scores, original tasks: &#91;'Phase recognition', 'Tool presence detection', 'Action recognition', 'Skill assessment'&#93;

- [src-c9cbc5eb54c8903d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L17314)
- [src-caf6e317f497a9ad](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1477)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Action recognition · Videos + Action labels · release task · ev-06399a1cadfd8295
- Phase recognition · Videos + Phase labels · release task · ev-06399a1cadfd8295
- Skill assessment · Videos + Skill scores · release task · ev-06399a1cadfd8295
- Tool presence detection · Videos + Tool labels · release task · ev-06399a1cadfd8295

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Action recognition (derived): Videos → Action labels

- Phase recognition (derived): Videos → Phase labels

- Skill assessment (derived): Videos → Skill scores

- Tool presence detection (derived): Videos → Tool labels

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://endovissub-workflowandskill.grand-challenge.org/EndoVisSub-WorkflowAndSkill/)

Cholecystectomy.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Phase recognition | Phase labels | Unknown |
| Tool presence detection | Tool labels | Unknown |
| Action recognition | Action labels | Unknown |
| Skill assessment | Skill scores | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
