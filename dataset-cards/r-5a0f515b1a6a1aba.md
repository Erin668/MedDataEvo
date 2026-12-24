# [AIDA-E_2](../dataset-cards/r-5a0f515b1a6a1aba.md) [↗](https://aidasub-clebarrett.grand-challenge.org/home/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-5a0f515b1a6a1aba | inferred |
| Dataset family id | f-e4ede032235634a6 | inferred |
| Release year | 2015 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Gastroenterology | verified_present |
| Reported anatomy | Esophagus | reported |
| Organ | Unknown | unknown |
| Reported condition | Barrett's Esophagus | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Endoscopy | reported |
| Reported scale | 157 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Images | verified_present |
| Output structure | Mucosal classes | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Mucosal classes | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Barrett mucosa classification | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Challenge registration and download link | verified_present |
| Licence | Unknown | unknown |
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

[AIDA-E_2 — aidasub-clebarrett.grand-challenge.org](https://aidasub-clebarrett.grand-challenge.org/home/) — Source reports imaging modality: &#91;'Confocal laser endomicroscopy'&#93;, input structure: Images, anatomical region: &#91;'Esophagus'&#93;, medical specialty: &#91;'Gastroenterology'&#93;, annotation type: &#91;'Mucosal classes'&#93;, annotation granularity: Image, output structure: Mucosal classes, original tasks: &#91;'Barrett mucosa classification'&#93;, disease: &#91;"Barrett's esophagus"&#93;

[AIDA-E_2 — aidasub-clebarrett.grand-challenge.org](https://aidasub-clebarrett.grand-challenge.org/home/) — Source reports access type: Challenge registration and download link

- [src-fbaef62306c4255e](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L5906)
- [src-e6630cbbf341b611](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L637)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: derived_from_verified_fields. Eligible analyses: none.

- Barrett mucosa classification · Images + Mucosal classes · release task · ev-beeba8aa8b2a5a0a

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · E · Core eligibility 000. First documented availability: unresolved.

Open core requirements: dataset_name, release_year, supervision, target_capabilities.

- Barrett mucosa classification (derived): Images → Mucosal classes

## Endoscopy screening

Endoscopy · partial · [1](https://aidasub-clebarrett.grand-challenge.org/home/)

In vivo microscopy. First training release scheduled for November 2015.

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Barrett mucosa classification | Mucosal classes | Unknown |


[Methods and open questions](../docs/endoscopy_verification_report.md)
