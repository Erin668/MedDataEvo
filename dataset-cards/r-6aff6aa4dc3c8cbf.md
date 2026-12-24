# [MRNet](../dataset-cards/r-6aff6aa4dc3c8cbf.md) [↗](https://stanfordmlgroup.github.io/competitions/mrnet/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-6aff6aa4dc3c8cbf | inferred |
| Dataset family id | f-924304354ef448e2 | inferred |
| Release year | 2018 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Knee | reported |
| Organ | Unknown | unknown |
| Reported condition | Knee MR abnormalities | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR | reported |
| Reported scale | 1370 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Multisequence knee MRI exam | verified_present |
| Output structure | Abnormality, ACL tear and meniscal tear labels | verified_present |
| Sample representation | Multisequence knee MRI exam + Abnormality, ACL tear and meniscal tear labels | verified_present |
| Annotation type | Abnormality, ACL tear and meniscal tear labels | verified_present |
| Annotation granularity | Examination | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Abnormality detection, ACL tear classification, Meniscal tear classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | Unknown | unknown |
| Paper url | https://pubmed.ncbi.nlm.nih.gov/30481176/ | verified_present |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[MRNet study or documentation](https://stanfordmlgroup.github.io/competitions/mrnet/) — Exam-level classification with nonexclusive findings.

[MRNet study or documentation](https://pubmed.ncbi.nlm.nih.gov/30481176/) — MRNet original publication.

- [src-4fa7d2873bc43095](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L14034)
- [src-9c4d6f49409c33f2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1216)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [MRNet](https://stanfordmlgroup.github.io/competitions/mrnet/).

## Global screening

MRI · field evidence. MRNet original publication. [Methods](../docs/phase2_verification.md)

- [Training](https://stanfordmlgroup.github.io/competitions/mrnet/?trk=public_profile_project-title) — 1,130 examinations

- [Abnormal](https://stanfordmlgroup.github.io/competitions/mrnet/?trk=public_profile_project-title) — 1,104 examinations

- [ACL tear](https://stanfordmlgroup.github.io/competitions/mrnet/?trk=public_profile_project-title) — 319 examinations

- [Meniscal tear](https://stanfordmlgroup.github.io/competitions/mrnet/?trk=public_profile_project-title) — 508 examinations

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · B · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year.

- ACL tear classification (unknown): No unique binding

- Abnormality detection (unknown): No unique binding

- Meniscal tear classification (unknown): No unique binding

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
