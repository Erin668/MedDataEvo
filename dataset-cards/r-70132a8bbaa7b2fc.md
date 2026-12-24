# [MED-NODE](../dataset-cards/r-70132a8bbaa7b2fc.md) [↗](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-70132a8bbaa7b2fc | inferred |
| Dataset family id | f-82a0765300c2925b | inferred |
| Release year | 2015 | verified_present |
| Version | Unknown | unknown |
| Institution | University Medical Center Groningen | verified_present |
| Country | Unknown | unknown |
| Medical specialty | Dermatology | verified_present |
| Reported anatomy | Skin | reported |
| Organ | Skin | verified_present |
| Reported condition | Brain | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | Dermoscopy | reported |
| Reported scale | 170 | reported |
| Number of patients | Unknown | unknown |
| Number of images | 170 | verified_present |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Non-dermoscopic photograph | verified_present |
| Output structure | Melanoma or naevus | verified_present |
| Sample representation | Non-dermoscopic photograph + Melanoma or naevus | verified_present |
| Annotation type | Diagnostic category | verified_present |
| Annotation granularity | Image | verified_present |
| Reported label | True | reported |
| Reported task | Cls | reported |
| Original tasks | Diagnostic classification | verified_present |
| Subsequent tasks | Residual convolutional network classification benchmark | verified_present |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Public archive with requested paper attribution | verified_present |
| Licence | Unknown | unknown |
| Paper url | https://doi.org/10.1016/j.eswa.2015.04.034 | verified_present |
| Verification status | partial | inferred |
| Review notes | Formal licence, patient identities and first release year were not established.; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Two-dimensional medical images (verified_present)
- Image-level or sample-level labels (verified_present)
- Classification and recognition (verified_present)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[MED-NODE &#124; Groningen describes 70 melanoma and 100 naevus images](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) — Groningen describes 70 melanoma and 100 naevus images.

[MED-NODE &#124; Giotis et al](https://doi.org/10.1016/j.eswa.2015.04.034) — Giotis et al. describe computer-assisted diagnosis using non-dermoscopic photographs.

[MED-NODE &#124; Residual convolutional network classification benchmark](https://pmc.ncbi.nlm.nih.gov/articles/PMC8921379/) — Residual convolutional network classification benchmark

[MED-NODE &#124; Download and paper citation on a page dated July 2015](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) — Download and paper citation on a page dated July 2015. This is documented availability rather than the exact launch date.

[MED-NODE — Resource name checked against the source describing the original cohort or challenge.](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/index.html) — Resource name checked against the source describing the original cohort or challenge.

- [src-ddb011b57812eeb5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L114)
- [src-a3d63cc910bb862c](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L158)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: direct. Eligible analyses: representation, supervision, objective, scale.

Identity evidence: [MED-NODE](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/index.html).

## Global screening

Cross-specialty · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · A · Core eligibility 111. First documented availability: 2015.

All three primary criteria met.

- Diagnostic classification (derived): Non-dermoscopic photograph → Melanoma or naevus

## Dermatology review

MED-NODE digital clinical photographs. Formal licence, patient identities and first release year were not established.

[Review and counting rules](../docs/dermatology_verification_report.md) · [Evidence ledger](../data/exports/dermatology_verified.jsonl)

| Checked field | Value | Evidence |
|---|---|---|
| release year | 2015 | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| organ | Skin | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| medical specialty | Dermatology | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| imaging modality | Clinical photography | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| homepage url | https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/ | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| number of images | 170 | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| anatomical region | Skin | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| disease | Melanoma, Melanocytic nevus | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| original tasks | Diagnostic classification | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| input structure | Non-dermoscopic photograph | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| output structure | Melanoma or naevus | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| sample representation | Non-dermoscopic photograph + Melanoma or naevus | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| annotation type | Diagnostic category | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| annotation granularity | Image | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| access type | Public archive with requested paper attribution | [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) |
| paper url | https://doi.org/10.1016/j.eswa.2015.04.034 | [1](https://doi.org/10.1016/j.eswa.2015.04.034) |
| publication year | 2015 | [1](https://doi.org/10.1016/j.eswa.2015.04.034) |
| subsequent tasks | Residual convolutional network classification benchmark | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8921379/) |

- [Source](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) Groningen describes 70 melanoma and 100 naevus images. {"image_categories": {"melanoma": 70, "naevus": 100}}

- [Source](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) The distribution page was last changed in July 2015. {"public_availability_by": 2015}

## Brain MRI screening

Excluded · Source not established

Imported anatomy or modality outside the brain MRI review.


[Methods and open questions](../docs/brain_mri_verification_report.md)
