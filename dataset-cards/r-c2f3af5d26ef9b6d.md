# [TCGA-COAD](../dataset-cards/r-c2f3af5d26ef9b6d.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-coad/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-c2f3af5d26ef9b6d | inferred |
| Dataset family id | f-76dba8875463bc44 | inferred |
| Release year | 2014 | verified_present |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Unknown | unknown |
| Reported anatomy | Colon | reported |
| Organ | Unknown | unknown |
| Reported condition | Colon cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 25 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 8387 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Unknown | unknown |
| Output structure | Unknown | unknown |
| Sample representation | Unknown | unknown |
| Annotation type | Unknown | unknown |
| Annotation granularity | Unknown | unknown |
| Reported label | False | reported |
| Reported task | Cls | reported |
| Original tasks | Unknown | unknown |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | TCIA download under stated file licence | verified_present |
| Licence | CC BY 3.0 | verified_present |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Classification and recognition (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[TCGA-COAD - The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/collection/tcga-coad/) — TCGA-COAD archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities.

- [src-09455e3f932ecffe](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L9122)
- [src-9c09a34a7d5ffcab](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L896)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: insufficient evidence. Eligible analyses: scale.

Identity evidence: [TCGA-COAD](https://www.cancerimagingarchive.net/collection/tcga-coad/).

## Global screening

CT and X-ray · field evidence. TCGA-COAD archive. Human. The version 1 date, where available, identifies the archive deposit. Counts apply to the displayed snapshot across modalities. [Methods](../docs/phase2_verification.md)

- [TCGA-COAD archive total](https://www.cancerimagingarchive.net/collection/tcga-coad/) — 25 Human subjects

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-coad/) — 32 studies

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-coad/) — 93 series

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-coad/) — 8,387 images

- [Images (component)](https://www.cancerimagingarchive.net/collection/tcga-coad/) — 25 subjects

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: input_structure, original_tasks, output_structure, sample_representation or complete task bindings, supervision, target_capabilities.

## Chest CT screening

Review Queue · unresolved · Source not established

Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Mixed Collection · component_only · [1](https://www.cancerimagingarchive.net/collection/tcga-coad/)

Archive lists CT and this location. Joint series coverage and subject counts remain unresolved.

[Colon](https://www.cancerimagingarchive.net/collection/tcga-coad/) — modality CT


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Pathology screening

Linked Cohort · unresolved · [1](https://www.cancerimagingarchive.net/collection/tcga-coad/)

TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue.


[Methods and open questions](../docs/pathology_verification_report.md)
