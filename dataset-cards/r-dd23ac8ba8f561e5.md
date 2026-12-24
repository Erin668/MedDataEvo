# [KNOAP2020](../dataset-cards/r-dd23ac8ba8f561e5.md) [↗](https://knoap2020.grand-challenge.org/Home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-dd23ac8ba8f561e5 | inferred |
| Dataset family id | f-52000b3f066c155e | inferred |
| Release year | 2020 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Knee | reported |
| Organ | Unknown | unknown |
| Reported condition | Osteoarthritis | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR, X-Ray | reported |
| Reported scale | 30 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Knee MRI, radiograph and clinical variables | verified_present |
| Output structure | Incident symptomatic radiographic osteoarthritis | verified_present |
| Sample representation | Knee MRI, radiograph and clinical variables + Incident symptomatic radiographic osteoarthritis | verified_present |
| Annotation type | Incident symptomatic radiographic osteoarthritis | verified_present |
| Annotation granularity | Knee | verified_present |
| Reported label | True | reported |
| Reported task | Pred | reported |
| Original tasks | Outcome prediction | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images, Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[Home - KNOAP2020 - Grand Challenge](https://knoap2020.grand-challenge.org/Home/) — Knee-level prediction at 6.5 years. Baseline includes clinical variables.

- [src-a9db461caeef5e1f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L1394)
- [src-001cc14ca94bf60d](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L2146)
- [src-dd929cb619fbd0f4](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L290)
- [src-b8652e4712052042](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L350)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [KNOAP2020](https://knoap2020.grand-challenge.org/Home/).

## Global screening

MRI · field evidence. Knee-level prediction at 6.5 years. Baseline includes clinical variables. [Methods](../docs/phase2_verification.md)

- [Planned test set](https://knoap2020.grand-challenge.org/Home/) — 423 knees

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- Outcome prediction (direct): Knee MRI, radiograph and clinical variables → Incident symptomatic radiographic osteoarthritis

## Chest X-ray screening

Excluded · Source not established

Imported scope identifies a different anatomical target, procedure or imaging modality.


[Methods and open questions](../docs/chest_xray_verification_report.md)

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
