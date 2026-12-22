# How ophthalmic imaging datasets represent a clinical observation

[Review register](ophthalmology_verification_report.md) · [Lineage](../data/exports/ophthalmology_lineage.jsonl)

## The same photograph can support new questions

[DRIVE](https://drive.grand-challenge.org/) supplies 40 retinal photographs for vessel segmentation. [RITE](https://eye.medicine.uiowa.edu/rite-dataset) adds artery and vein labels to those sets. Pooling the two as independent cohorts would inflate the sample count and could put the same photograph in training and evaluation. Preserve the DRIVE partition when comparing these annotations.

The [2021 RFMiD paper](https://www.mdpi.com/2306-5729/6/2/14) describes expert review across 46 conditions in 3,200 photographs. The [2022 MuReD deposit](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) combines and processes images from RFMiD, STARE and ARIA for multi-label classification. A change in the label vocabulary does not establish external validation. The precise intersection still requires image identifiers.

## From individual images to linked observations

The [2014 Duke OCT study](https://people.duke.edu/~sf59/Srinivasan_BOE_2014_dataset.htm) groups volumetric scans from 45 patients into normal, dry AMD and diabetic macular edema cohorts. The [2015 Duke study](https://people.duke.edu/~sf59/Chiu_BOE_2014_dataset.htm) distributes manual and automated markings for segmentation in diabetic macular edema. These tasks need different evaluation units. A single patient diagnosis can supervise many slices, whereas tracing boundaries requires spatial correspondence.

[PAPILA](https://www.nature.com/articles/s41597-022-01388-1) links both eyes of 244 patients to clinical tables. The [GAMMA challenge paper, section 2](https://arxiv.org/pdf/2202.06511) reports 300 fundus and OCT pairs from 276 patients. Glaucoma grading, fovea localization and disc and cup segmentation use different reference labels. Keep fellow eyes and modalities together when splitting by patient.

[OLIVES](https://arxiv.org/pdf/2209.11195) adds visits and treatment history from PRIME and TREX-DME. Its preprint describes 78,189 slices in 1,268 volumes. Predicting future response requires a time cutoff as well as patient grouping. Future visits must stay outside the model input.

## Image quality affects the task denominator

[DeepDRiD](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/) separates conventional photography, image quality and transfer to ultra-widefield imaging. Its regular and ultra-widefield groups have different patient counts. Their union cannot be inferred from those counts alone.

[DRAC, section 2](https://arxiv.org/pdf/2304.02389) uses ultra-widefield OCT angiography. The table shows why counting task assignments as images would be misleading.

| Objective | Train | Test | Reference |
|---|---:|---:|---|
| Lesion segmentation | 109 | 65 | Spatial lesion masks |
| Image quality | 665 | 438 | Quality grade |
| Retinopathy grading | 611 | 386 | Disease grade |

The collection comprises 1,103 images. A score on the grading subset describes performance under different eligibility conditions from a quality score on the whole collection.

## Surgical time and spatial detail

[Cataract-101](https://api.datacite.org/dois/10.5281/zenodo.1220951) provides surgical phase starts and surgeon experience. [CatRelDet](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) selects 22 of those videos for action relevance. In a separate lineage, [CaDIS](https://arxiv.org/abs/2110.10965) provides 4,670 annotated frames from 25 CATARACTS training videos. The [Cataract-1K authors](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md) distinguish 1,000 surgeries, phase labels for 56 videos and pixel labels for 2,256 frames from 30 videos. Frame density cannot substitute for independent operations when assessing generalization.

These examples document changes in released sample structure and supervision. They do not establish a field-wide adoption rate or improvement in clinical outcomes.
