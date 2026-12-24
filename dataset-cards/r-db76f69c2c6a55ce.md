# [FLARE23](../dataset-cards/r-db76f69c2c6a55ce.md) [↗](https://codalab.lisn.upsaclay.fr/competitions/12239)

[Home](../README.md) · [Interpretation](../docs/methodology.md) · [Inventory](../browse/by-year/README.md)

Inventory year is a proxy. Raw scale has no harmonized unit. Unknown values do not imply absence.

| Field | Value | Status |
|---|---|---|
| Release id | r-db76f69c2c6a55ce | inferred |
| Dataset family id | f-flare-challenges | verified_present |
| Release year | 2023 | inferred |
| Version | Unknown | unknown |
| Institution | Unknown | unknown |
| Country | Unknown | unknown |
| Medical specialty | Radiology | verified_present |
| Reported anatomy | Abdomen | reported |
| Organ | Unknown | unknown |
| Reported condition | Pan-cancer | reported |
| Clinical procedure | Unknown | unknown |
| Reported modality | CT | reported |
| Reported scale | 4500 | reported |
| Number of patients | Unknown | unknown |
| Number of images | Unknown | unknown |
| Number of volumes | Unknown | unknown |
| Number of frames | Unknown | unknown |
| Number of videos | Unknown | unknown |
| Number of qa pairs | Unknown | unknown |
| Input structure | Abdomen CT volume | verified_present |
| Output structure | Organ and pan-cancer segmentation labels | verified_present |
| Sample representation | Unknown | unknown |
| Annotation type | Organ and pan-cancer segmentation labels | verified_present |
| Annotation granularity | Voxel | verified_present |
| Reported label | True | reported |
| Reported task | Seg | reported |
| Original tasks | Organ segmentation, Tumour segmentation | verified_present |
| Subsequent tasks | Unknown | unknown |
| Potential applications | Unknown | unknown |
| Newly added information | Unknown | unknown |
| Access type | Unknown | unknown |
| Licence | Unknown | unknown |
| Paper url | Unknown | unknown |
| Verification status | partial | inferred |
| Review notes | Incomplete axis coverage; Check identity, dates, units, task scope and rights | inferred |

## Research axes

- Three-dimensional medical volumes (inferred)
- Other or unknown supervision (inferred)
- Segmentation (inferred)

## Lineage

No verified edge recorded.

## Evidence

Latest verified release field: 2026-12-24

[FLARE23 — github.com](https://github.com/JunMa11/FLARE/blob/main/README.md) — Documented medical specialty = &#91;'Radiology'&#93;, imaging modality = &#91;'CT'&#93;, anatomical region = &#91;'Abdomen'&#93;, input structure = Abdomen CT volume, output structure = Organ and pan-cancer segmentation labels, annotation type = &#91;'Organ and pan-cancer segmentation labels'&#93;, annotation granularity = Voxel, original tasks = &#91;'Organ segmentation', 'Tumour segmentation'&#93;

[FLARE23 — codalab.lisn.upsaclay.fr](https://codalab.lisn.upsaclay.fr/competitions/12239) — Documented homepage url = https://codalab.lisn.upsaclay.fr/competitions/12239

[FLARE 2023 Challenge](https://github.com/JunMa11/FLARE) — FLARE23 denotes FLARE 2023 Challenge. Catalogue spelling retained. This identifies the resource and does not certify a particular file revision.

- [src-70673cce889cf1c5](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/skills/project-imaging-x-discovery/datasets.json#L7730)
- [src-2005facd4ac6e30a](https://github.com/uni-medical/Project-Imaging-X/blob/4931716290fa965e1a73dbfdf265d9c79676e248/README.md#L809)

## Analysis readiness

[Criteria](../docs/analysis_readiness.md) · Sample evidence: manual_review. Eligible analyses: none.

Identity evidence: [FLARE23](https://github.com/JunMa11/FLARE).

- Organ segmentation · Task output is not isolated in the verified claim · release task · ev-06d5c16054101b0d
- Tumour segmentation · Task output is not isolated in the verified claim · release task · ev-06d5c16054101b0d

## Global screening

CT and X-ray · field evidence. Prior field evidence retained. Remaining gaps require independent documentation. [Methods](../docs/phase2_verification.md)

## Historical evidence

[Gap audit](../docs/phase3a_audit.md) · D · Core eligibility 000. First documented availability: unresolved.

Open core requirements: release_year, sample_representation or complete task bindings, supervision, target_capabilities.

- Organ segmentation (unknown): Task output is not isolated in the verified claim

- Tumour segmentation (unknown): Task output is not isolated in the verified claim

## Chest CT screening

Excluded · Source not established

Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive.


[Methods and open questions](../docs/chest_ct_verification_report.md)

## Abdominal CT screening

Abdominal Ct · partial · [1](https://github.com/JunMa11/FLARE/blob/main/README.md) [2](https://codalab.lisn.upsaclay.fr/competitions/12239) [3](https://github.com/JunMa11/FLARE)

| Reported subset | Unit | Count |
|---|---|---|
| Training | volumes | 4000 |
| Partial labels | volumes | 2200 |
| Unlabelled | volumes | 1800 |

Task scope

| Objective | Annotation | Sample scope |
|---|---|---|
| Organ segmentation | Organ and pan-cancer segmentation labels | Unknown |
| Tumour segmentation | Organ and pan-cancer segmentation labels | Unknown |


[Methods and open questions](../docs/abdominal_ct_verification_report.md)
