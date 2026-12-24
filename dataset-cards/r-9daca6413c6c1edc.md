# [ISBI-AIDA-CECI](../dataset-cards/r-9daca6413c6c1edc.md) [↗](https://aidasub-cleceliachy.grand-challenge.org/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-9daca6413c6c1edc | inferred |
| Dataset family id | f-5e33785ed9f28ea9 | inferred |
| Release year | 2015 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Liver, Stomach | reported |
| Organ | Unknown | unknown |
| Reported condition | Celiac diseases | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 181 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Images | verified_present |
| Output structure | Mucosal damage classes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Mucosal damage classes | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Celiac mucosa classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Challenge registration and download link | verified_present |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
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

[ISBI-AIDA-CECI — aidasub-cleceliachy.grand-challenge.org](https://aidasub-cleceliachy.grand-challenge.org/) — Source reports imaging modality: &#91;'Confocal laser endomicroscopy'&#93;, input structure: Images, anatomical region: &#91;'Small intestine'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Mucosal damage classes'&#93;, annotation granularity: Image, output structure: Mucosal damage classes, original tasks: &#91;'Celiac mucosa classification'&#93;, disease: &#91;'Celiac disease'&#93;

[ISBI-AIDA-CECI — aidasub-cleceliachy.grand-challenge.org](https://aidasub-cleceliachy.grand-challenge.org/) — Source reports access type: Challenge registration and download link

- [src-3921b1c6e942722c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L6018)
- [src-ba4c15337e07a8f4](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L644)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Celiac mucosa classification · Images + Mucosal damage classes · release task · ev-bb1d522f3fe8f073

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Celiac mucosa classification (derived): Images → Mucosal damage classes

## Abdominal CT screening

Excluded · Source not established

Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities.


[Methods and open questions](../docs/abdominal_ct_verification_report.md)

## Endoscopy screening

Endoscopy · partial · [1](https://aidasub-cleceliachy.grand-challenge.org/)

Small bowel mucosa. First training release scheduled for November 2015.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Celiac mucosa classification | Mucosal damage classes | Unknown |

- [related view](r-b2126b24d93f3931.md) — Shared project documentation. Check task, edition and sample identifiers before pooling. [Source](https://aidasub-cleceliachy.grand-challenge.org/)

[Methods and open questions](../docs/endoscopy_verification_report.md)
