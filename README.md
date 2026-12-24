# MedDataEvo

[Phase 3A audit](docs/phase3a_audit.md) · [Historical coverage](data/exports/three_axis_coverage.csv) · [Research queue](data/exports/phase3a_verification_queue.csv)

[Global review](docs/phase2_verification.md) · [Screening ledger](data/exports/global_screening_ledger.csv) · [Verification backlog](data/exports/verification_backlog.csv)

[Phase 2A audit](docs/phase2a_audit.md) · [Analysis readiness](docs/analysis_readiness.md) · [Eligible releases](browse/by-readiness/README.md)

## The Evolution of Medical AI Through the Lens of Datasets

How has the evolution of medical datasets reflected and shaped the development of medical artificial intelligence?

This research inventory follows changes in what a model observes, what supervision accompanies each sample and which capabilities researchers evaluate. It supports survey screening and evidence review. It contains metadata only.

**1,143 candidate releases** · **1,005 families (3 verified)** · **952 partially checked records** · [Migration audit](docs/migration.md)

## Dataset Evolution Graph

[Comparative study](docs/evolution/README.md) · [MIMIC-CXR](docs/evolution/mimic.md) · [ISIC and HAM10000](docs/evolution/isic.md) · [Cholec80](docs/evolution/cholec.md) · [Interactive HTML download](assets/figures/evolution/all.html) · [GraphML](data/exports/evolution/all.graphml)

## Brain MRI evidence review

[Verification](docs/brain_mri_verification_report.md) · [Evolution](docs/brain_mri_evolution.md) · [Graph](docs/evolution/brain.md) · [Records](data/exports/brain_mri_verified.jsonl) · [Corrections](data/exports/brain_mri_corrections.csv) · [Lineage](data/exports/brain_mri_lineage.jsonl)

## Abdominal CT evidence review

[Verification](docs/abdominal_ct_verification_report.md) · [Evolution](docs/abdominal_ct_evolution.md) · [Graph](docs/evolution/abdomen.md) · [Records](data/exports/abdominal_ct_verified.jsonl) · [Corrections](data/exports/abdominal_ct_corrections.csv) · [Lineage](data/exports/abdominal_ct_lineage.jsonl)

## Chest CT evidence review

[Verification](docs/chest_ct_verification_report.md) · [Evolution](docs/chest_ct_evolution.md) · [Graph](docs/evolution/ct.md) · [Records](data/exports/chest_ct_verified.jsonl) · [Corrections](data/exports/chest_ct_corrections.csv) · [Lineage](data/exports/chest_ct_lineage.jsonl)

## Chest radiography evidence review

[Verification](docs/chest_xray_verification_report.md) · [Evolution](docs/chest_xray_evolution.md) · [Graph](docs/evolution/chest.md) · [Records](data/exports/chest_xray_verified.jsonl) · [Corrections](data/exports/chest_xray_corrections.csv) · [Lineage](data/exports/chest_xray_lineage.jsonl)

## Endoscopy evidence review

[Scope and source tables](docs/endoscopy_verification_report.md) · [Evolution](docs/endoscopy_evolution.md) · [Records](data/exports/endoscopy_verified.jsonl) · [Corrections](data/exports/endoscopy_corrections.csv) · [Lineage](data/exports/endoscopy_lineage.jsonl)

## Pathology evidence review

[Scope and source tables](docs/pathology_verification_report.md) · [Evolution](docs/pathology_evolution.md) · [Records](data/exports/pathology_verified.jsonl) · [Corrections](data/exports/pathology_corrections.csv) · [Lineage](data/exports/pathology_lineage.jsonl)

## Ophthalmology evidence review

[Scope and open questions](docs/ophthalmology_verification_report.md) · [Evolution](docs/ophthalmology_evolution.md) · [Records](data/exports/ophthalmology_verified.jsonl) · [Corrections](data/exports/ophthalmology_corrections.csv) · [Lineage](data/exports/ophthalmology_lineage.jsonl)

## Dermatology evidence review

[Screening and ISIC task tables](docs/dermatology_verification_report.md) · [Historical analysis](docs/dermatology_evolution.md) · [Field corrections](data/exports/dermatology_corrections.csv) · [Records](data/exports/dermatology_verified.jsonl) · [Lineage](data/exports/dermatology_lineage.jsonl)

Compare clinical photographs, dermoscopic images and histology separately. The classification audit matches public image identifiers across challenge years. Counts in different tracks may refer to the same observations.

## Evidence and identity

[Verification workflow](docs/verification_workflow.md) · [Family model](docs/dataset_family_model.md) · [Independent sources](docs/adding_new_datasets.md) · [Field coverage](docs/coverage.md) · [Quality report](QUALITY_REPORT.md)

The inventory distinguishes 1013 datasets from releases and families. There are 1124 original candidates and 19 independently registered candidates. Claims target explicit IDs at five levels. A family assignment does not verify release metadata.

## Explore the inventory

[Year](browse/by-year/README.md) · [Representation](browse/by-representation/README.md) · [Supervision](browse/by-supervision/README.md) · [Capability](browse/by-capability/README.md) · [Modality](browse/by-modality/README.md) · [Specialty](browse/by-specialty/README.md) · [Task](browse/by-task/README.md) · [Organ](browse/by-organ/README.md) · [Anatomy](browse/by-anatomy/README.md) · [Condition](browse/by-condition/README.md) · [Procedure](browse/by-procedure/README.md) · [Annotation](browse/by-annotation/README.md) · [Access](browse/by-access/README.md) · [Licence](browse/by-licence/README.md)

## Historical coverage

![Inventory chronology](assets/figures/timeline.svg)

[Timeline](timeline/README.md) · [Input dimensions](assets/figures/inputs.svg) · [Task indicators](assets/figures/objectives.svg) · [Analysis tables and missingness](analysis/README.md)

Which signals became available together? When did annotations enable new evaluations on existing observations? Dates reflect inventory coverage. A decline at the end of the series may reflect incomplete indexing.

## Three independent axes

| Axis | Research question | Vocabulary |
|---|---|---|
| A | What can a model observe? | [13 representations](taxonomy/representations.yaml) |
| B | What information guides learning? | [18 forms of supervision](taxonomy/supervision.yaml) |
| C | Which capabilities are evaluated? | [21 objectives](taxonomy/capabilities.yaml) |

[Historical framework](docs/historical_framework.md) · [Field coverage](docs/data_dictionary.md)

## Sample structure and reuse

- **From video to annotated frames.** [CholecSeg8k](dataset-cards/r-63b8064da6b410a6.md) [↗](https://huggingface.co/datasets/minwoosun/CholecSeg8k) extracts images from [Cholec80](dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80). A frame and its segmentation mask support spatial evaluation. The frame count cannot measure additional patients.
- **From an image to multiple questions.** The [PathologyVQA](dataset-cards/r-7f47348d590ed2d1.md) [↗](https://pathvqachallenge.grand-challenge.org) challenge illustrates how one image can support several question–answer pairs. Image and question counts describe different units.

[Evidence-backed lineage](lineage/README.md) · [Review queue](data/review/queue.json)

## Reproduce and contribute

Use Python 3.9–3.12. Run `make setup` then `make all`. On Windows, run `python -m pip install -r requirements.txt`, `python scripts/pipeline.py` and `python -m unittest discover -s tests`. Only `make fetch` retrieves pinned sources. [Exports](data/exports/) include CSV and JSON Lines.

Read the [methods](docs/methodology.md), [inclusion criteria](docs/inclusion_criteria.md), [limitations](docs/limitations.md) and [contribution guide](CONTRIBUTING.md). All automated labels require review.

## Attribution and citation

The initial inventory comes from [Project Imaging-X](https://github.com/uni-medical/Project-Imaging-X). Cite [the survey](https://arxiv.org/abs/2603.27460), [MedDataEvo](CITATION.cff) and the relevant original dataset publications. See [attribution and licensing](ATTRIBUTION.md).
