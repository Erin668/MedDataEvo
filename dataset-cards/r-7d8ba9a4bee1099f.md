# [CRC100K](../dataset-cards/r-7d8ba9a4bee1099f.md) [↗](https://opendatalab.org.cn/CRC100K/download)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-7d8ba9a4bee1099f | inferred |
| Dataset family id | f-be568e54c611075b | inferred |
| Release year | 2018 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Pathology | verified_present |
| Reported anatomy | Colon | reported |
| Organ | Unknown | unknown |
| Reported condition | Colorectal Cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Histopathology (Patch) | reported |
| Reported scale | 100k | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Histology image | verified_present |
| Output structure | patch labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | patch labels | verified_present |
| Annotation granularity | Patch | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Tissue classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | registration | inferred |
| Licence | CC BY 4.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (inferred)
- Image-level or sample-level labels (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[CRC100K — api.datacite.org](https://api.datacite.org/dois/10.5281/zenodo.1214456) — NCT-CRC-HE-100K distribution. Distinguish validation set.

- [src-e27e1c21a23d378f](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L4338)
- [src-f98a741d26238cd1](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L513)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Tissue classification · Histology image + patch labels · 100000 training patches · ev-24f0994b413dd2e1

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, supervision, target_capabilities.

- Tissue classification (derived): Histology image → patch labels

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Pathology · partial · [1](https://api.datacite.org/dois/10.5281/zenodo.1214456)

NCT-CRC-HE-100K distribution. Distinguish validation set. Imported mirror contents not independently compared.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Tissue classification | patch labels | 100000 training patches |


[Methods and open questions](../docs/pathology_verification_report.md)
