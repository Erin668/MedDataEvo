# Chest radiography across institutions

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/chest.json) · [GRAPHML](../../data/exports/evolution/chest.graphml) · [SVG](../../assets/figures/evolution/chest.svg) · [PDF](../../assets/figures/evolution/chest.pdf) · [HTML](../../assets/figures/evolution/chest.html)

The NIH eight-label study reported 108,948 images from 32,717 patients [NA](https://arxiv.org/pdf/1705.02315). The fourteen-label distribution contains 112,120 images from 30,805 patients [NB](https://www.kaggle.com/nih-chest-xrays/data). CheXNet documents use by 2017 [NC](https://arxiv.org/abs/1711.05225). A subsequent study describes an update [ND](https://arxiv.org/pdf/2010.03975). The change in patient counts leaves membership unresolved. ChestMNIST reduces spatial resolution while retaining the multilabel problem [L](https://arxiv.org/pdf/2010.14925). ChestX-Det instead provides expert annotations at lesion level [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326).

At Stanford, CheXpert represents uncertainty explicitly in labels extracted from reports [NM](https://arxiv.org/pdf/1901.07031). CheXpert Plus links images to narrative text and clinical metadata [NN](https://arxiv.org/pdf/2405.19538). In Spain, PadChest used both medical annotation and a learned text classifier [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441). PadChest-GR adds bilingual statements and positive-finding boxes [NL](https://arxiv.org/abs/2411.05085). These targets distinguish whether a model can name a finding from whether it can locate the evidence for its statement.

Clinical data also move across institutional boundaries. NODE21 pools images for detection and generation [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192). CheXmask applies one segmentation method across source collections [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/). Its source list and reuse conditions changed between releases [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/). A shared model can propagate similar errors across institutions. ICG-CXR pairs examinations from within each contributing resource to study change [NR](https://arxiv.org/pdf/2503.23149). A generated change remains a model prediction.

The MIMIC-CXR and JPG nodes here refer to the same inventory IDs as in the MIMIC case. Only new edges appear in this panel. Codes refer to the source register below.

The four-finding and PA studies distinguish reference adjudication from task expansion [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest). CLiP adds device-specific annotations [CA](https://www.nature.com/articles/s41597-021-01066-8). CheXlocalize reserves the representative-point benchmark for the test set [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize). MS-CXR pairs regions with phrases [CE](https://physionet.org/content/ms-cxr/0.1/), whereas MS-CXR-T uses progression states for image pairs and semantic relationships for sentence pairs [CF](https://physionet.org/content/ms-cxr-t/1.0.0/). The Chest ImaGenome input is shared with the MIMIC case.

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2017 | Documented use | [ChestX-ray14](../../dataset-cards/r-1bee3311faaca48b.md) | NIH Clinical Center | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) |
| 2017 | Paper | [ChestX-ray8](../../dataset-cards/r-d9c2f9cd69d954d7.md) | NIH Clinical Center | [NA](https://arxiv.org/pdf/1705.02315) |
| 2018 | Challenge | [RSNA Pneumonia](../../dataset-cards/r-5d962faa93ba864f.md) | NIH archive | [NG](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) |
| 2019 | Release 2.0.0 | [MIMIC-CXR](../../dataset-cards/r-7c17108a9049e653.md) | BIDMC, Boston. Patients with emergency chest imaging in 2011–2016, followed across the hospital archive in that interval. | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| 2019 | Release 2.0.0 | [MIMIC-CXR-JPG](../../dataset-cards/r-61c7bb9c296df102.md) | MIMIC-CXR DICOM files and reports | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| 2019 | Preprint | [PadChest](../../dataset-cards/r-3e83a57966a8368d.md) | San Juan, Spain | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) |
| 2019 | Paper | [CheXpert](../../dataset-cards/r-21d28687d0910ad2.md) | Stanford Hospital | [NM](https://arxiv.org/pdf/1901.07031) |
| 2019 | Reference study | [NIH adjudication](../../dataset-cards/r-2794ded36d36ff0e.md) | NIH archive | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| 2020 | MedMNIST preprint | [ChestMNIST](../../dataset-cards/r-14331ba64490f49a.md) | NIH ChestX-ray14 | [L](https://arxiv.org/pdf/2010.14925) |
| 2021 | Release 1.0 | [Chest ImaGenome](../../dataset-cards/r-54a291876ddcaac6.md) | MIMIC-CXR images and reports | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| 2021 | Preprint | [ChestX-Det](../../dataset-cards/r-259bd33b08cabbe0.md) | NIH ChestX-ray14 | [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326) |
| 2021 | Deposit | [VinDr-CXR](../../dataset-cards/r-5acc218b1843cb36.md) | Two Vietnamese hospitals | [NP](https://physionet.org/content/vindr-cxr/1.0.0/) |
| 2021 | Paper | [CLiP](../../dataset-cards/r-4495369308418dbc.md) | NIH ChestX-ray14 | [CA](https://www.nature.com/articles/s41597-021-01066-8) |
| 2021 | Reference study | [NIH PA test](../../dataset-cards/r-a1fb7b3f6f8e435d.md) | Adjudication test set | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| 2022 | Deposit | [MS-CXR](../../dataset-cards/r-46658e99671c7865.md) | MIMIC-CXR and Chest ImaGenome | [CE](https://physionet.org/content/ms-cxr/0.1/) |
| 2022 | Paper | [CheXlocalize](../../dataset-cards/r-19de5cc05fe484a2.md) | CheXpert validation and test sets | [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize) |
| 2023 | Deposit | [MS-CXR-T](../../dataset-cards/r-c3fa70e0084f34ae.md) | Chest ImaGenome progression data and sentence sources | [CF](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| 2024 | Challenge report | [NODE21](../../dataset-cards/r-6f7cb3a02d8ac530.md) | JSRT, PadChest, ChestX-ray14 and Open-I | [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192) |
| 2024 | Preprint | [PadChest-GR](../../dataset-cards/r-46c89bc7da716bf1.md) | PadChest | [NL](https://arxiv.org/abs/2411.05085) |
| 2024 | Preprint | [CheXpert Plus](../../dataset-cards/r-1709263e9943fa5f.md) | Stanford CheXpert extension | [NN](https://arxiv.org/pdf/2405.19538) |
| 2025 | Deposit | [CheXmask 1.0](../../dataset-cards/r-967b0c42455a0cc6.md) | Five radiographic source collections | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| 2025 | Deposit | [CXR-LT 2.0](../../dataset-cards/r-d4e257d968768d11.md) | MIMIC images and reports | [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| 2025 | Preprint | [ICG-CXR](../../dataset-cards/r-6dcabae90405662e.md) | MIMIC-CXR and CheXpert Plus | [NR](https://arxiv.org/pdf/2503.23149) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/chest.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E33 | ChestX-ray14 → ChestMNIST | benchmark | Authors resize NIH images to grayscale 28 by 28 inputs and retain the fourteen targets. | [L](https://arxiv.org/pdf/2010.14925) |
| E34 | ChestX-ray14 → ChestX-Det | derivation | Three radiologists annotate boxes and contours on a subset. | [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326) |
| E37 | ChestX-ray14 → NODE21 | integration | The public pool includes NIH images with nodule box supervision. | [NH](https://node21.grand-challenge.org/Data/) |
| E38 | PadChest → NODE21 | integration | The organizer names PadChest as another component of the training pool. | [NH](https://node21.grand-challenge.org/Data/) |
| E39 | PadChest → PadChest-GR | derivation | New bilingual statements connect present findings to reader boxes. | [NL](https://arxiv.org/abs/2411.05085) |
| E40 | CheXpert → CheXpert Plus | derivation | The authors augment CheXpert with reports, metadata and automated text annotations. Exact membership remains unresolved. | [NN](https://arxiv.org/pdf/2405.19538) |
| E41 | MIMIC-CXR-JPG → CXR-LT 2.0 | benchmark | The challenge maps JPG images to an expanded finding vocabulary and new evaluation tasks. | [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| E42 | MIMIC-CXR → CXR-LT 2.0 | derivation | The original clinical narratives supply text for label extraction. | [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| E43 | MIMIC-CXR → ICG-CXR | integration | The investigators attribute 7784 longitudinal quadruples to MIMIC-CXR. | [NR](https://arxiv.org/pdf/2503.23149) |
| E44 | CheXpert Plus → ICG-CXR | integration | The investigators attribute 3655 longitudinal quadruples to CheXpert Plus. | [NR](https://arxiv.org/pdf/2503.23149) |
| E45 | ChestX-ray8 → CheXmask 1.0 | integration | The authors name this source for HybridGNet masks. Exact parent edition and image coverage require matching. | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| E46 | CheXpert → CheXmask 1.0 | integration | The authors name this source for HybridGNet masks. Exact parent edition and image coverage require matching. | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| E47 | PadChest → CheXmask 1.0 | integration | The authors name this source for HybridGNet masks. Exact parent edition and image coverage require matching. | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| E48 | VinDr-CXR → CheXmask 1.0 | integration | The authors name this source for HybridGNet masks. Exact parent edition and image coverage require matching. | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| E49 | MIMIC-CXR-JPG → CheXmask 1.0 | integration | The authors name this source for HybridGNet masks. Exact parent edition and image coverage require matching. | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| E50 | ChestX-ray14 → CLiP | derivation | Readers classified device positions and traced lines on existing radiographs. | [CA](https://www.nature.com/articles/s41597-021-01066-8) |
| E51 | ChestX-ray14 → NIH adjudication | derivation | Three-reader adjudication provides a four-finding reference. | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| E52 | NIH adjudication → NIH PA test | derivation | The same PA test images received a wider set of labels and normality assessments. | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| E53 | CheXpert → CheXlocalize | derivation | Radiologists marked pathology masks and representative points for evaluation. | [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize) |
| E54 | Chest ImaGenome → MS-CXR | derivation | Candidate sentences and regions inform reviewed phrase supervision. | [CE](https://physionet.org/content/ms-cxr/0.1/) |
| E55 | MIMIC-CXR → MS-CXR | derivation | MIMIC-CXR images provide the visual input to phrase grounding. | [CE](https://physionet.org/content/ms-cxr/0.1/) |
| E56 | Chest ImaGenome → MS-CXR-T | derivation | The temporal classification task uses reviewed progression labels. The sentence task has additional sources. | [CF](https://physionet.org/content/ms-cxr-t/1.0.0/) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| ChestX-ray14 | Frontal radiograph | Patient intersection with original paper unresolved | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) |
| ChestX-ray8 | Frontal radiograph | Original paper cohort | [NA](https://arxiv.org/pdf/1705.02315) |
| RSNA Pneumonia | Frontal DICOM converted from PNG | New expert regions on selected images | [NG](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) |
| MIMIC-CXR | Study with one or more DICOM views and a free-text report. 377,110 images in 227,835 studies. | Retrospective source studies | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| MIMIC-CXR-JPG | Normalized JPEG linked to a study label row | Same radiographs, new encoding and labels | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| PadChest | Multiple projection views with Spanish reports and demographics | 160868 images in the paper cohort | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) |
| CheXpert | Frontal and lateral radiographs grouped by examination | 224316 radiographs | [NM](https://arxiv.org/pdf/1901.07031) |
| NIH adjudication | NIH radiograph with view and age | 4374 images | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| ChestMNIST | 28 by 28 grayscale image | Resized source images | [L](https://arxiv.org/pdf/2010.14925) |
| Chest ImaGenome | Frontal radiograph linked to an anatomy-centred scene graph | Reused imaging with generated and curated supervision | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| ChestX-Det | NIH chest radiograph | 3578 selected images with new labels | [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326) |
| VinDr-CXR | Adult chest radiograph | 18000 selected adult images | [NP](https://physionet.org/content/vindr-cxr/1.0.0/) |
| CLiP | NIH chest radiograph | 30083 radiographs from 3791 patients | [CA](https://www.nature.com/articles/s41597-021-01066-8) |
| NIH PA test | PA view from the four-finding test partition | 810 PA images | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| MS-CXR | Chest radiograph and finding phrase | 1162 pairs | [CE](https://physionet.org/content/ms-cxr/0.1/) |
| CheXlocalize | CheXpert validation and test images | Reference and benchmark readers differ | [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize) |
| MS-CXR-T | Frontal image pairs or sentence pairs | Separate image and sentence tasks | [CF](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| NODE21 | Frontal radiograph | Public training pool of 4882 images | [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192) |
| PadChest-GR | Radiograph paired with bilingual finding sentences | 4555 retained studies with bilingual supervision | [NL](https://arxiv.org/abs/2411.05085) |
| CheXpert Plus | DICOM or PNG radiograph with report and demographic metadata | Existing studies linked to reports and demographics | [NN](https://arxiv.org/pdf/2405.19538) |
| CheXmask 1.0 | Source image identifier and anatomy contours | 657566 automated masks, no new exposure inferred | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| CXR-LT 2.0 | MIMIC-CXR-JPG images with report-derived findings | Existing images, new labels and partitions | [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| ICG-CXR | Prior image with a progression prompt | 11439 quadruples across 7388 patients | [NR](https://arxiv.org/pdf/2503.23149) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| ChestX-ray14 | Report-mined disease indicators | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) |
| ChestX-ray8 | Eight text-mined disease labels/Manual reference boxes | [NA](https://arxiv.org/pdf/1705.02315) |
| RSNA Pneumonia | Study and image labels/Opacity regions | [NG](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) |
| MIMIC-CXR | Clinical narrative at study level | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| MIMIC-CXR-JPG | NegBio and CheXpert report labels with uncertainty | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| PadChest | UMLS findings/Differential diagnoses/Anatomical locations | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) |
| CheXpert | Fourteen observations with uncertainty | [NM](https://arxiv.org/pdf/1901.07031) |
| NIH adjudication | Adjudicated labels | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| ChestMNIST | Fourteen disease indicators | [L](https://arxiv.org/pdf/2010.14925) |
| Chest ImaGenome | Atlas boxes, report-derived attributes and temporal comparisons with curated reference data | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| ChestX-Det | Bounding boxes/Polygons | [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326) |
| VinDr-CXR | Local finding boxes/Global labels | [NP](https://physionet.org/content/vindr-cxr/1.0.0/) |
| CLiP | Device position/Line delineation | [CA](https://www.nature.com/articles/s41597-021-01066-8) |
| NIH PA test | Fourteen findings/Normality | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| MS-CXR | Phrase-linked bounding boxes | [CE](https://physionet.org/content/ms-cxr/0.1/) |
| CheXlocalize | Reference segmentations/Representative points | [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize) |
| MS-CXR-T | Change labels/Paraphrase or contradiction | [CF](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| NODE21 | Nodule bounding boxes | [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192) |
| PadChest-GR | Positive and negative statements/Reader bounding boxes | [NL](https://arxiv.org/abs/2411.05085) |
| CheXpert Plus | CheXbert labels/RadGraph annotations | [NN](https://arxiv.org/pdf/2405.19538) |
| CheXmask 1.0 | Run-length masks and quality scores | [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| CXR-LT 2.0 | Noisy labels/Manual reference labels/Held-out disease labels | [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| ICG-CXR | Subsequent image and explanation | [NR](https://arxiv.org/pdf/2503.23149) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| ChestX-ray14 → ChestMNIST | Multi-label classification | Multi-label classification | Compact multi-label recognition | Benchmark construction, Format conversion | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) [L](https://arxiv.org/pdf/2010.14925) |
| ChestX-ray14 → ChestX-Det | Multi-label classification | Abnormality detection, Region delineation | Instance segmentation | Annotation enrichment, Task reformulation | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) [NE](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [NF](https://arxiv.org/abs/2104.10326) |
| ChestX-ray14 → NODE21 | Multi-label classification | Nodule detection, Nodule generation | Nodule detection and generation | Annotation enrichment, Task reformulation, Dataset combination, Benchmark construction | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192) |
| PadChest → NODE21 | Multi-label report classification | Nodule detection, Nodule generation | Nodule detection and generation | Annotation enrichment, Task reformulation, Dataset combination, Benchmark construction | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) [NH](https://node21.grand-challenge.org/Data/) [NI](https://arxiv.org/abs/2401.02192) |
| PadChest → PadChest-GR | Multi-label report classification | Grounded report generation, Finding localization | Grounded report generation | Annotation enrichment, Task reformulation, Multimodal integration | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) [NL](https://arxiv.org/abs/2411.05085) |
| CheXpert → CheXpert Plus | Uncertainty-aware classification | Finding classification, Structured report analysis | Image and text modelling | Annotation enrichment, Multimodal integration, Synthetic annotation generation | [NM](https://arxiv.org/pdf/1901.07031) [NN](https://arxiv.org/pdf/2405.19538) |
| MIMIC-CXR-JPG → CXR-LT 2.0 | Standardize preprocessing and structured targets | Long-tailed classification, Expert-set classification, Zero-shot generalization | Rare and unseen finding recognition | Annotation enrichment, Task reformulation, Synthetic annotation generation, Benchmark construction | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| MIMIC-CXR → CXR-LT 2.0 | Support image and report research | Long-tailed classification, Expert-set classification, Zero-shot generalization | Rare and unseen finding recognition | Annotation enrichment, Synthetic annotation generation | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [NQ](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| MIMIC-CXR → ICG-CXR | Support image and report research | Counterfactual generation | Interpretable change generation | Task reformulation, Multimodal integration, Dataset combination | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [NR](https://arxiv.org/pdf/2503.23149) |
| CheXpert Plus → ICG-CXR | Finding classification, Structured report analysis | Counterfactual generation | Interpretable change generation | Task reformulation, Multimodal integration, Dataset combination | [NN](https://arxiv.org/pdf/2405.19538) [NR](https://arxiv.org/pdf/2503.23149) |
| ChestX-ray8 → CheXmask 1.0 | Weakly supervised classification, Disease localization | Anatomical segmentation | Anatomy segmentation | Annotation enrichment, Task reformulation, Synthetic annotation generation, Dataset combination | [NA](https://arxiv.org/pdf/1705.02315) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| CheXpert → CheXmask 1.0 | Uncertainty-aware classification | Anatomical segmentation | Anatomy segmentation | Annotation enrichment, Task reformulation, Synthetic annotation generation, Dataset combination | [NM](https://arxiv.org/pdf/1901.07031) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| PadChest → CheXmask 1.0 | Multi-label report classification | Anatomical segmentation | Anatomy segmentation | Annotation enrichment, Task reformulation, Synthetic annotation generation, Dataset combination | [NJ](https://arxiv.org/abs/1901.07441) [NK](https://arxiv.org/pdf/1901.07441) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| VinDr-CXR → CheXmask 1.0 | Abnormality localization, Disease classification | Anatomical segmentation | Anatomy segmentation | Annotation enrichment, Task reformulation, Synthetic annotation generation, Dataset combination | [NP](https://physionet.org/content/vindr-cxr/1.0.0/) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| MIMIC-CXR-JPG → CheXmask 1.0 | Standardize preprocessing and structured targets | Anatomical segmentation | Anatomy segmentation | Annotation enrichment, Task reformulation, Synthetic annotation generation, Dataset combination | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [NS](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| ChestX-ray14 → CLiP | Multi-label classification | Device position classification, Line segmentation | Device localization | Annotation enrichment, Task reformulation | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) [CA](https://www.nature.com/articles/s41597-021-01066-8) |
| ChestX-ray14 → NIH adjudication | Multi-label classification | Finding classification | Reader-based evaluation | Re-annotation, Benchmark construction | [NB](https://www.kaggle.com/nih-chest-xrays/data) [NC](https://arxiv.org/abs/1711.05225) [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| NIH adjudication → NIH PA test | Finding classification | Finding classification, Normality assessment | Normality assessment | Re-annotation, Annotation enrichment, Task reformulation | [CB](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| CheXpert → CheXlocalize | Uncertainty-aware classification | Pathology localization, Saliency evaluation | Saliency evaluation | Annotation enrichment, Task reformulation, Benchmark construction | [NM](https://arxiv.org/pdf/1901.07031) [CC](https://aimi.stanford.edu/datasets/chexlocalize) [CD](https://github.com/rajpurkarlab/cheXlocalize) |
| Chest ImaGenome → MS-CXR | Structure localized observations and change | Phrase grounding | Phrase grounding | Re-annotation, Annotation enrichment, Task reformulation | [I](https://physionet.org/content/chest-imagenome/1.0.0/) [CE](https://physionet.org/content/ms-cxr/0.1/) |
| MIMIC-CXR → MS-CXR | Support image and report research | Phrase grounding | Phrase grounding | Annotation enrichment, Task reformulation | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [CE](https://physionet.org/content/ms-cxr/0.1/) |
| Chest ImaGenome → MS-CXR-T | Structure localized observations and change | Progression classification, Temporal sentence similarity | Temporal reasoning | Re-annotation, Annotation enrichment, Benchmark construction | [I](https://physionet.org/content/chest-imagenome/1.0.0/) [CF](https://physionet.org/content/ms-cxr-t/1.0.0/) |

## Unresolved relationships

- E35 · ChestX-ray8 ↔ ChestX-ray14. An update is described, but the cited aggregate counts cannot establish a nested cohort. [NA](https://arxiv.org/pdf/1705.02315) [NB](https://www.kaggle.com/nih-chest-xrays/data) [ND](https://arxiv.org/pdf/2010.03975)
- E36 · ChestX-ray14 ↔ RSNA Pneumonia. The organizer calls the 112000-image NIH source CXR8. Exact release correspondence remains open. [NB](https://www.kaggle.com/nih-chest-xrays/data) [NG](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en)
- Which examinations survived the NIH update? The two published patient totals preclude a simple cumulative interpretation. [NA](https://arxiv.org/pdf/1705.02315) [NB](https://www.kaggle.com/nih-chest-xrays/data)
- Which image identifiers persist across CheXpert and Plus? Sections 3.1 and 3.2 disagree with the comparison table on the image denominator. [NN](https://arxiv.org/pdf/2405.19538)
- Which examinations contributed to both NODE21 and CheXmask? Shared parent collections alone cannot identify them. [NH](https://node21.grand-challenge.org/Data/) [NO](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/)

## Source register

- C · [MIMIC-CXR 2.0.0, Abstract and Methods](https://physionet.org/content/mimic-cxr/2.0.0/)
- CA · [CLiP data descriptor, methods and source](https://www.nature.com/articles/s41597-021-01066-8)
- CB · [NIH expert labels, adjudication and PA subset](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest)
- CC · [Stanford AIMI, CheXlocalize annotation sets](https://aimi.stanford.edu/datasets/chexlocalize)
- CD · [CheXlocalize authors, validation and test provenance](https://github.com/rajpurkarlab/cheXlocalize)
- CE · [MS-CXR 0.1, annotation workflow](https://physionet.org/content/ms-cxr/0.1/)
- CF · [MS-CXR-T 1.0.0, temporal benchmarks](https://physionet.org/content/ms-cxr-t/1.0.0/)
- I · [Chest ImaGenome 1.0, Methods and gold standard](https://physionet.org/content/chest-imagenome/1.0.0/)
- J · [MIMIC-CXR-JPG 2.0.0, Methods and Data description](https://physionet.org/content/mimic-cxr-jpg/2.0.0/)
- L · [Yang et al., MedMNIST Classification Decathlon, DermaMNIST and Table 1](https://arxiv.org/pdf/2010.14925)
- NA · [Wang et al., original eight-label cohort](https://arxiv.org/pdf/1705.02315)
- NB · [NIH distribution, data card](https://www.kaggle.com/nih-chest-xrays/data)
- NC · [Rajpurkar et al., CheXNet training set](https://arxiv.org/abs/1711.05225)
- ND · [Secondary account of the NIH update](https://arxiv.org/pdf/2010.03975)
- NE · [ChestX-Det authors, annotations](https://github.com/Deepwise-AILab/ChestX-Det-Dataset)
- NF · [Lian et al., ChestX-Det preprint](https://arxiv.org/abs/2104.10326)
- NG · [RSNA, challenge dataset description](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en)
- NH · [NODE21 organizers, public training sources](https://node21.grand-challenge.org/Data/)
- NI · [NODE21 challenge analysis](https://arxiv.org/abs/2401.02192)
- NJ · [Bustos et al., PadChest preprint](https://arxiv.org/abs/1901.07441)
- NK · [PadChest construction and final labeled set](https://arxiv.org/pdf/1901.07441)
- NL · [PadChest-GR authors, abstract](https://arxiv.org/abs/2411.05085)
- NM · [Irvin et al., CheXpert](https://arxiv.org/pdf/1901.07031)
- NN · [CheXpert Plus, sections 3.1–3.6](https://arxiv.org/pdf/2405.19538)
- NO · [CheXmask 1.0.0, source list and methods](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/)
- NP · [VinDr-CXR, dataset description](https://physionet.org/content/vindr-cxr/1.0.0/)
- NQ · [CXR-LT version history and tasks](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/)
- NR · [ProgEmu, ICG-CXR assembly](https://arxiv.org/pdf/2503.23149)
- NS · [CheXmask 0.1, source list and licence](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/)
