# [BraTS 2022](../dataset-cards/r-423c2da854ccfd4f.md) [↗](https://www.synapse.org/%5C#%21Synapse:syn27046444/wiki/616571)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-423c2da854ccfd4f | inferred |
| Dataset family id | f-e8525df0795e7768 | inferred |
| Release year | 2022 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Neuroradiology | verified_present |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Glioma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 1470 | reported |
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
| Reported task | Seg | reported |
| Original tasks | Tumour segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[The Brain Tumor Segmentation Challenge (2022 Continuous Updates & Generalizability Assessment)](https://zenodo.org/records/6362180/files/TheBrainTumorSegmentationChallenge%282022ContinuousUpdates%26GeneralizabilityAssessment%29_03-16-2022_10-27-47.pdf?download=1#page=19) — Protocol specifies 2021 training data and independent evaluation cohorts. Planned evaluation is not evidence of delivery.

- [src-b9dc2e8d4145b780](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12770)
- [src-62106593807ef802](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1137)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

MRI · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Tumour segmentation (unknown): No unique binding

## Brain MRI screening

Brain Mri · partial · [1](https://zenodo.org/records/6362180/files/TheBrainTumorSegmentationChallenge%282022ContinuousUpdates%26GeneralizabilityAssessment%29_03-16-2022_10-27-47.pdf?download=1#page=19)

Protocol specifies 2021 training data and independent evaluation cohorts. Planned evaluation is not evidence of delivery. Unverified edition dates and rights remain open where absent.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tumour segmentation | Unknown | Unknown |

- [planned_reuse](r-389325d568023d7b.md) — The protocol specifies 2021 training data. Execution and participant overlap remain unverified. [Source](https://zenodo.org/records/6362180/files/TheBrainTumorSegmentationChallenge%282022ContinuousUpdates%26GeneralizabilityAssessment%29_03-16-2022_10-27-47.pdf?download=1#page=19)

[Methods and open questions](../docs/brain_mri_verification_report.md)
