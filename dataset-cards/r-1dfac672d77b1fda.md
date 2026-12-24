# [SAGES-CVS](../dataset-cards/r-1dfac672d77b1fda.md) [↗](https://www.cvschallenge.org/the-challenge-2)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-1dfac672d77b1fda | inferred |
| Dataset family id | f-a4df3ca9a30a17f1 | inferred |
| Release year | 2024 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Surgery | verified_present |
| Reported anatomy | Gallbladder, Cystic Duct, Cystic Artery, Hepatocystic Triangle, Liver | reported |
| Organ | Unknown | unknown |
| Reported condition | surgical skill | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 18000 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | 1000 | verified_present |
| Number of qa pairs | Unknown | unknown |
| Input structure | Videos | verified_present |
| Output structure | Binary safety criteria | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Binary safety criteria | verified_present |
| Annotation granularity | Criterion | verified_present |
| Reported label | True | reported |
| Reported task | Cls, Seg | reported |
| Original tasks | Critical view of safety assessment | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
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

[SAGES-CVS — www.cvschallenge.org](https://www.cvschallenge.org/the-challenge-2) — Source reports imaging modality: &#91;'Laparoscopy'&#93;, input structure: Videos, anatomical region: &#91;'Gallbladder'&#93;, medical specialty: &#91;'Surgery'&#93;, annotation type: &#91;'Binary safety criteria'&#93;, annotation granularity: Criterion, output structure: Binary safety criteria, original tasks: &#91;'Critical view of safety assessment'&#93;

[SAGES-CVS — www.cvschallenge.org](https://www.cvschallenge.org/the-challenge-2) — Source reports number of videos: 1000, number of annotators: 3

- [src-5ac7a7c4792a37a2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L17506)
- [src-a610d36f474d6248](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1489)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Critical view of safety assessment · Videos + Binary safety criteria · release task · ev-0c349a0bb1d07fed

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Critical view of safety assessment (derived): Videos → Binary safety criteria

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://www.cvschallenge.org/the-challenge-2)

Three criteria and 18 frames per case.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Critical view of safety assessment | Binary safety criteria | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
