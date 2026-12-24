# [The Dresden Surgical Anatomy Dataset](../dataset-cards/r-bddbd412e873a13a.md) [↗](https://zenodo.org/records/6958337)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-bddbd412e873a13a | inferred |
| Dataset family id | f-3a1c29d554748244 | inferred |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Surgery | verified_present |
| Reported anatomy | Abdominal organs, vessel structures | reported |
| Organ | Unknown | unknown |
| Reported condition | surgical anatomy | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 32 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 13195 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Images | verified_present |
| Output structure | Organ masks | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Organ masks | verified_present |
| Annotation granularity | Pixel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Anatomical segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | open | inferred |
| Licence | Unknown | unknown |
| Paper url | https://doi.org/10.1038/s41597-022-01719-2 | verified_present |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Medical videos (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-22

[The Dresden Surgical Anatomy Dataset — www.nature.com](https://www.nature.com/articles/s41597-022-01719-2) — Source reports imaging modality: &#91;'Laparoscopy'&#93;, input structure: Images, anatomical region: &#91;'Abdomen'&#93;, medical specialty: &#91;'Surgery'&#93;, annotation type: &#91;'Organ masks'&#93;, annotation granularity: Pixel, output structure: Organ masks, original tasks: &#91;'Anatomical segmentation'&#93;

[The Dresden Surgical Anatomy Dataset — www.nature.com](https://www.nature.com/articles/s41597-022-01719-2) — Source reports number of images: 13195

[The Dresden Surgical Anatomy Dataset for Abdominal Organ Segmentation in Surgical Data Science](https://doi.org/10.1038/s41597-022-01719-2) — Source reports publication year: 2023, paper url: https://doi.org/10.1038/s41597-022-01719-2

- [src-bb7aeb1426dfa4d2](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L18114)
- [src-997940dd7d3a7756](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L1527)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Anatomical segmentation · Images + Organ masks · release task · ev-890c298aed16adcb

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Anatomical segmentation (derived): Images → Organ masks

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://www.nature.com/articles/s41597-022-01719-2) [2](https://doi.org/10.1038/s41597-022-01719-2) [3](https://api.datacite.org/dois/10.5281/zenodo.6958337)

Script deposit is distinct from image archive.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Anatomical segmentation | Organ masks | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
