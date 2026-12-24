# [Farsiu Ophthalmology 2013](../dataset-cards/r-ceeeafd215193eac.md) [↗](https://people.duke.edu/~sf59/RPEDC_Ophth_2013_dataset.htm)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ceeeafd215193eac | inferred |
| Dataset family id | f-b0c9f3ab26a5ec94 | inferred |
| Release year | 2013 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Age-related macular degeneration | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | OCT | reported |
| Reported scale | 384 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Spectral-domain OCT image | verified_present |
| Output structure | boundary traces | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | boundary traces | verified_present |
| Annotation granularity | boundary | verified_present |
| Reported label | True | reported |
| Reported task | Seg/Cls | reported |
| Original tasks | Layer segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Research only | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition, Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[Farsiu Ophthalmology 2013 — people.duke.edu](https://people.duke.edu/~sf59/software.html) — 35400 B-scans from 269 AMD and 115 control participants.

[Farsiu Ophthalmology 2013 — doi.org](https://doi.org/10.1016/j.ophtha.2013.07.013) — Quantitative Classification of Eyes with and without Intermediate Age-related Macular Degeneration Using Optical Coherence Tomography (Crossref publication date)

[Farsiu Ophthalmology 2013 — people.duke.edu](https://people.duke.edu/~sf59/software.html) — Duke software and data page restricts use to research. Contact the licensing office for other uses.

- [src-2f8a7d82854cd7f7](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L17122)
- [src-7cdbb22629e473cc](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1448)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Layer segmentation · Spectral-domain OCT image + boundary traces · release task · ev-89235b9148156f42

## Global screening

Other imaging · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Layer segmentation (derived): Spectral-domain OCT image → boundary traces

## Ophthalmology screening

Ophthalmology · partial · [1](https://people.duke.edu/~sf59/software.html) [2](https://doi.org/10.1016/j.ophtha.2013.07.013)

35400 B-scans from 269 AMD and 115 control participants.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Layer segmentation | boundary traces | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
