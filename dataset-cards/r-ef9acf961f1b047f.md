# [Corneal Nerve Tortuosity](../dataset-cards/r-ef9acf961f1b047f.md) [↗](http://bioimlab.dei.unipd.it/Data%5C%20Sets.htm)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-ef9acf961f1b047f | inferred |
| Dataset family id | f-b0f7094d3e102492 | inferred |
| Release year | 2011 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Ophthalmology | verified_present |
| Reported anatomy | Retina | reported |
| Organ | Unknown | unknown |
| Reported condition | Nerve Tortuosity | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Microscopy | reported |
| Reported scale | 30 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 30 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | In vivo confocal microscopy image | verified_present |
| Output structure | image grade | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | image grade | verified_present |
| Annotation granularity | image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Nerve tortuosity grading | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | https://pubmed.ncbi.nlm.nih.gov/21775658/ | verified_present |
| Verification status | partial | inferred |
| Review notes | Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[Corneal Nerve Tortuosity — pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/21775658/) — Corneal Nerve Tortuosity — imaging_modality, anatomical_region, input_structure, medical_specialty, number_of_images, publication_year, original_tasks, annotation_type, output_structure, annotation_granularity, paper_url

- [src-eedab8a39c06c30b](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6674)
- [src-a0bd8fcfb47da685](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L698)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Nerve tortuosity grading · In vivo confocal microscopy image + image grade · release task · ev-67f455409339395a

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Nerve tortuosity grading (derived): In vivo confocal microscopy image → image grade

## Pathology screening

Excluded · [1](https://pubmed.ncbi.nlm.nih.gov/21775658/)

Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory.


[Methods and open questions](../docs/pathology_verification_report.md)

## Ophthalmology screening

Ophthalmology · partial · [1](https://pubmed.ncbi.nlm.nih.gov/21775658/)

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Nerve tortuosity grading | image grade | Unknown |


[Methods and open questions](../docs/ophthalmology_verification_report.md)
