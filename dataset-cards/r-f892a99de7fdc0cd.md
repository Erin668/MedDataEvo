# [$$-RegPro2023](../dataset-cards/r-f892a99de7fdc0cd.md) [↗](https://muregpro.github.io/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-f892a99de7fdc0cd | inferred |
| Dataset family id | f-e6397051bd0e339e | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Prostate | reported |
| Organ | Prostate | inferred |
| Reported condition | Prostate cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | MR/ US | reported |
| Reported scale | 108 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Prostate MRI and transrectal ultrasound | verified_present |
| Output structure | Spatial alignment | verified_present |
| Sample representation | Prostate MRI and transrectal ultrasound + Spatial alignment | verified_present |
| Annotation type | Spatial alignment | verified_present |
| Annotation granularity | Image pair | verified_present |
| Reported label | True | reported |
| Reported task | Reg/lmk | reported |
| Original tasks | Image registration | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Shared name; Shared url; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Registration and reconstruction (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[$$-RegPro2023 study or documentation](https://muregpro.github.io/) — Same MR and transrectal ultrasound challenge across inventory views.

- [src-07e8ed16d8a423aa](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L12386)
- [src-1688a1957ec04794](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1113)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: none.

Identity evidence: [$$-RegPro2023](https://muregpro.github.io/).

## Global screening

MRI · field evidence. Same MR and transrectal ultrasound challenge across inventory views. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · C · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year, supervision.

- Image registration (direct): Prostate MRI and transrectal ultrasound → Spatial alignment

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
