# [BraTS 2023](../dataset-cards/r-364332e2efdba5ca.md) [↗](https://www.synapse.org/%5C#%21Synapse:syn51156910/wiki/622351)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-364332e2efdba5ca | inferred |
| Dataset family id | f-8590eaae46982238 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Brain | reported |
| Organ | Brain | inferred |
| Reported condition | Glioma | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 5880 | reported |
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
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | requires_manual_review | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

- [src-9704094949585fb0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12786)
- [src-9a217ed25d6319e0](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1138)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: none.

## Global screening

MRI · component only. Paediatric track only. Other tracks require separate sources. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, input_structure, original_tasks, output_structure, release_year, sample_representation or complete task bindings, supervision, target_capabilities.

## Brain MRI screening

Component · component_only · [1](https://arxiv.org/pdf/2305.17033) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/)

Paediatric high-grade glioma segmentation on pre- and post-contrast T1, T2 and FLAIR. No extrapolation to adult tracks. Unverified edition dates and rights remain open where absent.

[BraTS-PEDs 2023](https://arxiv.org/pdf/2305.17033) — description Paediatric high-grade glioma segmentation on pre- and post-contrast T1, T2 and FLAIR. No extrapolation to adult tracks.

- [Documented use](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) — The pool lists HCP S1200 and BraTS 2023. Track coverage is unresolved.

[Methods and open questions](../docs/brain_mri_verification_report.md)
