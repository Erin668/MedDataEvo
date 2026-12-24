# Chest X-ray verification audit

[Evolution](chest_xray_evolution.md) · [Field evidence](../data/exports/chest_xray_verified.jsonl) · [Changes](../data/exports/chest_xray_corrections.csv) · [Lineage](../data/exports/chest_xray_lineage.jsonl) · [Statistics](../analysis/chest_xray/statistics.json)

Screened 97 imported rows and 19 independently registered resources representing 106 release records. README copies are excluded from the denominator. The screen includes every X-ray Datasets import, a cross-category review of titles, links, anatomy and modality, and secondary checks of mixed collections. It retains uncertain candidates, negative controls and explicitly registered sources. Component counts cannot be assigned to whole archives. The absence of a named chest component in a catalogue is insufficient to rule out incidental radiographs.

**41 partial reviews, 18 component-only records, 21 unresolved, 23 excluded, 3 fully verified.** A partial review establishes individual fields only. 25 records have 94 changed field comparisons including terminology normalization, missing values and exclusions. 18 releases have 38 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/chest_xray_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. Independent sources add records without rewriting the Project Imaging-X snapshot. They are excluded from corrections against that snapshot. Correction rows include normalization and filling unknowns. The release-level register distinguishes original links, component observations and verified fields. A mixed-modality code such as DX does not establish chest anatomy. CT, fluoroscopic tracking, mammography and synthetic images cannot be added to diagnostic radiograph totals. Named sources establish dataset-level reuse, not image or patient identity. The edited time of a mirror is not a release date. Publication years can denote first public preprints. The licence of derived labels does not grant rights to underlying scans. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Source rows |
|---|---|
| X-ray Datasets | 56 |
| Independent chest radiography sources | 19 |
| 3D CT Datasets | 15 |
| 3D PET Datasets | 5 |
| CT Datasets | 4 |
| MRI Datasets | 4 |
| Others | 3 |
| Histopathology | 2 |
| Ultrasound | 2 |
| OCT | 1 |
| Fundus Photography | 1 |
| PET | 1 |
| Microscopy | 1 |
| 3D Ultrasound Datasets | 1 |
| 3D Other Datasets | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 19 |
| release_year | 17 |
| medical_specialty | 44 |
| anatomical_region | 44 |
| disease | 16 |
| imaging_modality | 44 |
| number_of_patients | 11 |
| number_of_images | 22 |
| number_of_volumes | 0 |
| number_of_frames | 0 |
| number_of_videos | 0 |
| input_structure | 44 |
| output_structure | 44 |
| annotation_type | 44 |
| annotation_granularity | 44 |
| original_tasks | 44 |
| original_data_source | 14 |
| subsequent_tasks | 4 |
| access_type | 17 |
| licence | 15 |
| dataset_name | 16 |
| representation | 7 |
| supervision | 13 |
| target_capabilities | 13 |
| sample_representation | 4 |
| number_of_qa_pairs | 0 |
| number_of_annotators | 6 |
| official_split | 2 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [MIMIC-CXR v2.0.0](../dataset-cards/r-7c17108a9049e653.md) | chest radiography | partial | 22 | BIDMC, Boston. Emergency imaging selected patients whose hospital studies were retrieved for 2011–2016. | [1](https://physionet.org/content/mimic-cxr/2.0.0/) [2](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) [3](https://physionet.org/content/cad-chest/1.0/) [4](https://physionet.org/content/chest-imagenome/1.0.0/) [5](https://physionet.org/content/reflacx-xray-localization/1.0.0/) [6](https://physionet.org/content/egd-cxr/1.0.0/) [7](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) [8](https://arxiv.org/pdf/2503.23149) [9](https://pmc.ncbi.nlm.nih.gov/articles/PMC6908718/) [10](https://physionet.org/content/ms-cxr/0.1/) |
| [MIMIC-CXR-JPG v2.0.0](../dataset-cards/r-61c7bb9c296df102.md) | chest radiography | partial | 18 | Use the label row once per study. Paper abstract and report processing denominators differ. | [1](https://arxiv.org/pdf/1901.07042) [2](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) [3](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) [4](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) [5](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [6](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| [Chest ImaGenome v1.0.0](../dataset-cards/r-54a291876ddcaac6.md) | linked annotations | partial | 18 | Atlas localization and rule-based report processing. Graphs are not studies. | [1](https://physionet.org/content/chest-imagenome/1.0.0/) [2](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) [3](https://physionet.org/content/ms-cxr/0.1/) [4](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| [REFLACX v1.0.0](../dataset-cards/r-4192e9a062efd2f9.md) | linked annotations | partial | 15 | Five readers. A new reading does not imply a new examination. | [1](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| [Eye Gaze Data for Chest X-rays](../dataset-cards/r-b871a602d150fc0d.md) | linked annotations | partial | 15 | Emergency notes from MIMIC-IV informed selection. | [1](https://physionet.org/content/egd-cxr/1.0.0/) |
| [MIMIC-Ext-MIMIC-CXR-VQA](../dataset-cards/r-35be90875c607d30.md) | linked annotations | fully_verified | 17 | 48 question templates with paraphrases. Silver labels for development and gold-source testing. | [1](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| [CAD-Chest v1.0](../dataset-cards/r-e7e31222acb46487.md) | linked annotations | partial | 15 | 18 diseases in the uncertainty analysis. Counts refer to subject and study identifiers. | [1](https://physionet.org/content/cad-chest/1.0/) |
| [ChestX-ray8 (CVPR paper)](../dataset-cards/r-d9c2f9cd69d954d7.md) | chest radiography | partial | 13 | Original paper cohort. No automatic patient mapping to the expanded resource. | [1](https://arxiv.org/pdf/1705.02315) [2](https://openaccess.thecvf.com/content_cvpr_2017/papers/Wang_ChestX-ray8_Hospital-Scale_Chest_CVPR_2017_paper.pdf) [3](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [4](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) | chest radiography | partial | 11 | NIH distribution. Patient denominators differ from the eight-label paper. | [1](https://www.kaggle.com/nih-chest-xrays/data) [2](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [3](https://arxiv.org/pdf/2010.14925) [4](https://data.mendeley.com/datasets/jctsfj2sfn/1) [5](https://node21.grand-challenge.org/Data/) [6](https://arxiv.org/pdf/2010.03975) [7](https://arxiv.org/abs/1711.05225) [8](https://www.nature.com/articles/s41597-021-01066-8) [9](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| [CheXpert](../dataset-cards/r-21d28687d0910ad2.md) | chest radiography | partial | 13 | Stanford Hospital, October 2002 to July 2017. Consensus reference studies are separate from automatic training labels. | [1](https://arxiv.org/pdf/1901.07031) [2](https://arxiv.org/abs/1901.07031) [3](https://arxiv.org/pdf/2405.19538) [4](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [5](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) [6](https://stanfordmlgroup.github.io/competitions/chexpert/) [7](https://github.com/rajpurkarlab/cheXlocalize) |
| [CheXpert Plus](../dataset-cards/r-1709263e9943fa5f.md) | chest radiography | partial | 14 | Sections 3.1–3.2 report 223228 unique images. Table 1 lists 223462. The total is withheld pending reconciliation. | [1](https://arxiv.org/pdf/2405.19538) [2](https://arxiv.org/pdf/2503.23149) |
| [PadChest](../dataset-cards/r-3e83a57966a8368d.md) | chest radiography | partial | 15 | Original final labeled set. Later sources may count usable files differently. Manual physician annotations and machine predictions coexist. | [1](https://arxiv.org/abs/1901.07441) [2](https://bimcv.cipf.es/bimcv-projects/padchest/) [3](https://pubmed.ncbi.nlm.nih.gov/32877839/) [4](https://bimcv.cipf.es/bimcv-projects/padchest/padchest-dataset-research-use-agreement/) [5](https://arxiv.org/pdf/1901.07441) [6](https://arxiv.org/abs/2411.05085) [7](https://node21.grand-challenge.org/Data/) [8](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [9](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| [PadChest-GR](../dataset-cards/r-46c89bc7da716bf1.md) | chest radiography | partial | 13 | Positive sentences have up to two independently drawn box sets. No count of distinct patients inferred. | [1](https://arxiv.org/abs/2411.05085) [2](https://bimcv.cipf.es/bimcv-projects/padchest-gr/) |
| [CheXmask v1.0.0](../dataset-cards/r-967b0c42455a0cc6.md) | linked annotations | partial | 16 | Five sources in this version. Mask licence does not authorize redistribution of parent images. | [1](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| [CheXmask](../dataset-cards/r-c85457b5a9611bca.md) | linked annotations | partial | 14 | Six sources including CANDID-PTX. The aggregate is a mask count. The 1.0.0 licence differs. | [1](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| [CXR-LT](../dataset-cards/r-d4e257d968768d11.md) | linked annotations | partial | 16 | The imported link targets 2.0.0 for the 2024 challenge, published in 2025. The 2023 edition used fewer labels. | [1](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| [ICG-CXR](../dataset-cards/r-6dcabae90405662e.md) | linked annotations | partial | 12 | Clinical image pairs are reused. Generated examples cannot establish causal patient outcomes. Count unit is a quadruple. | [1](https://arxiv.org/pdf/2503.23149) [2](https://progemu.github.io/) |
| [ChestMNIST v1](../dataset-cards/r-14331ba64490f49a.md) | chest radiography | partial | 14 | Only the ChestMNIST component of MedMNIST v1. | [1](https://arxiv.org/pdf/2010.14925) [2](https://medmnist.com/v1) |
| [PneumoniaMNIST v1](../dataset-cards/r-e9bf4227ff44329e.md) | chest radiography | partial | 13 | Only the PneumoniaMNIST component. Do not equate processed splits with an uploader total. | [1](https://arxiv.org/pdf/2010.14925) [2](https://medmnist.com/v1) |
| [Chest X-ray](../dataset-cards/r-df729c8b50341745.md) | chest radiography | partial | 11 | Guangzhou. Uploader count differs from the derivative benchmark and may include different file selections. | [1](https://www.kaggle.com/paultimothymooney/chest-xray-pneumonia) [2](https://data.mendeley.com/datasets/jctsfj2sfn/1) |
| [COVIDx CXR-2](../dataset-cards/r-2e9aa495475ee6a5.md) | chest radiography | partial | 9 | The CXR-2 link now displays CXR-4. Only shared task context is asserted. An edition-specific total remains unresolved. | [1](https://www.kaggle.com/andyczhao/COVIDx-cxr2) |
| [Pneumothorax Masks X-Ray](../dataset-cards/r-0011e4c825fa8db3.md) | chest radiography | partial | 10 | Repackaged SIIM-ACR training and test material, including negatives. | [1](https://www.kaggle.com/vbookshelf/pneumothorax-chest-xray-images-and-masks) |
| [Chest XR COVID-19](../dataset-cards/r-fefbdd1d913f8206.md) | chest radiography | partial | 9 | Registration closed. | [1](https://cxr-covid19.grand-challenge.org/CXR-COVID19/) |
| [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) | chest radiography | partial | 16 | Includes 912 already augmented examples. These are not additional patients. | [1](https://data.mendeley.com/datasets/jctsfj2sfn/1) |
| [RSNA Pneumonia Detection](../dataset-cards/r-5d962faa93ba864f.md) | chest radiography | partial | 11 | RSNA describes 30000 selected radiographs. This is not the number of training files. | [1](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) [2](https://pubmed.ncbi.nlm.nih.gov/33937785/) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10881372/) |
| [VinBigData Chest X-ray](../dataset-cards/r-d0490ad6d3932e6f.md) | chest radiography | partial | 8 | VinDr authors confirm competition reuse. No transfer of the 28-label schema. | [1](https://physionet.org/content/vindr-cxr/1.0.0/) |
| [SIIM-FISABIO-RSNA COVID-19](../dataset-cards/r-a545624ed40a05b4.md) | chest radiography | partial | 9 | RSNA names RICORD and BIMCV. Exact release and patient mapping remain unresolved. | [1](https://www.rsna.org/artificial-intelligence/ai-image-challenge/covid-19-al-detection-challenge-2021) |
| [NODE21](../dataset-cards/r-6f7cb3a02d8ac530.md) | chest radiography | partial | 12 | Training set only. Test images have a separate release policy. | [1](https://node21.grand-challenge.org/Data/) [2](https://arxiv.org/abs/2401.02192) |
| [CRASS](../dataset-cards/r-d056a3f530f42d64.md) | chest radiography | partial | 8 | Segmentation challenge. Training and evaluation counts unresolved. | [1](https://crass.grand-challenge.org/Details/) |
| [COVIDGR](../dataset-cards/r-d67aa9898a9fd357.md) | chest radiography | partial | 10 | Positive cases had a positive PCR test within 24 hours of imaging. | [1](https://github.com/ari-dasci/OD-covidgr) |
| [ChestX-Det](../dataset-cards/r-259bd33b08cabbe0.md) | chest radiography | partial | 13 | Thirteen categories. The author source supports the dataset, not independent mirror integrity. | [1](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) [2](https://arxiv.org/abs/2104.10326) |
| [JSRT](../dataset-cards/r-7a91f4fcf86c0671.md) | chest radiography | partial | 13 | Original reader study. Readers are not distinct patients. | [1](https://pubmed.ncbi.nlm.nih.gov/10628457/) [2](https://node21.grand-challenge.org/Data/) |
| [Synthetic COVID-19 CXR](../dataset-cards/r-a4bb476fc9246db7.md) | synthetic | partial | 12 | Image synthesis. No clinical patient total inferred. | [1](https://github.com/hasibzunair/synthetic-covid-cxr-dataset) [2](https://arxiv.org/abs/2106.09759) |
| [MIDRC-RICORD-1c](../dataset-cards/r-e0b0ac20e2d0fa0c.md) | chest radiography | partial | 14 | TCIA release table distinguishes 998 studies and 1257 DICOM images. Challenge descriptions may round to 1000. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) |
| [VinDr-PCXR](../dataset-cards/r-f04d4215a0a0db6a.md) | chest radiography | partial | 17 | Vietnamese pediatric cohort under ten years of age. 36 critical findings and 15 diseases. | [1](https://physionet.org/content/vindr-pcxr/1.0.0/) [2](https://www.physionet.org/content/vindr-pcxr/1.0.0/) |
| [VinDr-CXR](../dataset-cards/r-5acc218b1843cb36.md) | chest radiography | partial | 17 | Two hospitals in Vietnam. 22 local and six global labels. Test adjudication differs from training. | [1](https://physionet.org/content/vindr-cxr/1.0.0/) [2](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) [3](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) | mixed collection | component_only | 0 | ChestMNIST and PneumoniaMNIST are distinct components. No parent totals transferred. | [1](https://medmnist.com/v1) |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | mixed collection | component_only | 0 | ChestMNIST and PneumoniaMNIST are distinct components. No parent totals transferred. | [1](https://medmnist.com/v1) |
| [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) | mixed collection | component_only | 0 | ChestMNIST and PneumoniaMNIST are distinct components. No parent totals transferred. | [1](https://medmnist.com/v1) |
| [National Lung Screening Trial](../dataset-cards/r-afa77b7c4bf75464.md) | mixed collection | component_only | 0 | Trial enrollment does not establish downloadable radiograph counts. | [1](https://www.cancerimagingarchive.net/collection/nlst/) |
| [National Lung Screening Trial (NLST)](../dataset-cards/r-50a88ba855f11a9a.md) | mixed collection | component_only | 0 | Trial enrollment does not establish downloadable radiograph counts. | [1](https://www.cancerimagingarchive.net/collection/nlst/) |
| [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) | mixed collection | component_only | 0 | CT nodule annotations are not automatically transferable to radiographs. | [1](https://www.cancerimagingarchive.net/collection/lidc-idri/) |
| [COVID-19-NY-SBU](../dataset-cards/r-cd14f5102f5d741d.md) | mixed collection | component_only | 0 | Chest radiographs documented alongside CT and MRI. No modality-specific total verified. | [1](https://www.cancerimagingarchive.net/collection/covid-19-ny-sbu/) |
| [COVID-19-NY-SBU](../dataset-cards/r-394e381474a2c33a.md) | mixed collection | component_only | 0 | Chest radiographs documented alongside CT and MRI. No modality-specific total verified. | [1](https://www.cancerimagingarchive.net/collection/covid-19-ny-sbu/) |
| [COVID-19-AR](../dataset-cards/r-f4cc892abbdae0c5.md) | mixed collection | component_only | 0 | The subject count covers CT, CR and DX together. No chest-only projection count inferred. | [1](https://www.cancerimagingarchive.net/collection/covid-19-ar/) |
| [BIMCV COVID-19+](../dataset-cards/r-53266cf66bba7b0c.md) | mixed collection | component_only | 0 | Reports, tests, CR, DX and CT. No CT slices counted as chest films. | [1](https://arxiv.org/abs/2006.01174) |
| [COVID-19-Image](../dataset-cards/r-e8f2c6c281d2d46e.md) | mixed collection | component_only | 0 | Continuously updated mix of CT and radiographs. No pooled image count. | [1](https://github.com/ieee8023/covid-chestxray-dataset/) [2](https://arxiv.org/abs/2006.11988) |
| [MedFM2023](../dataset-cards/r-fb71d41480f6484f.md) | mixed collection | component_only | 0 | The challenge also uses colon pathology and endoscopy. Aggregate counts withheld. | [1](https://medfm2023.grand-challenge.org/medfm2023/) |
| [Pulmonary Chest X-Ray (ChinaSet)](../dataset-cards/r-606c3d02c24d17ed.md) | mixed collection | component_only | 0 | Reference counts only. Mirror or segmentation subset identity and mask coverage remain unresolved. | [1](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf) |
| [Pulmonary Chest X-Ray Seg](../dataset-cards/r-c712cef6bf196ff4.md) | mixed collection | component_only | 0 | Reference counts only. Mirror or segmentation subset identity and mask coverage remain unresolved. | [1](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf) |
| [SZ-CXR](../dataset-cards/r-c5dc89cd4cb470b6.md) | chest radiography | partial | 11 | The paper studies lung segmentation and augmentation as preprocessing. Original masks and augmented counts are not inferred. | [1](https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub9356.pdf) [2](https://arxiv.org/abs/1803.01199) [3](https://arxiv.org/pdf/1803.01199) |
| [CoronaHack](../dataset-cards/r-a94ffedce010c392.md) | uncertain | unresolved | 0 | A secondary inventory reports 5910 cases. Primary provenance and exact file counts remain unresolved. | [1](https://arxiv.org/pdf/2012.08333) |
| [IRMA X-ray](../dataset-cards/r-e4645f5775149f62.md) | uncertain | unresolved | 0 | The institutional 15363-image IRMA record differs from the imported scale. Chest subset not authenticated. | [1](https://publications.rwth-aachen.de/record/667225) |
| [Covid-19 Image Dataset](../dataset-cards/r-86ca53b46a1353e0.md) | uncertain | unresolved | 0 | Chest candidate. Original labels, counts and provenance need source confirmation. |  |
| [SIIM-ACR Pneumothorax Seg](../dataset-cards/r-f25f0e130c945a51.md) | chest radiography | partial | 9 | Organizer task description. Repackaged stage counts excluded. | [1](https://www.kaggle.com/vbookshelf/pneumothorax-chest-xray-images-and-masks) [2](https://siim.org/research-journal/siim-machine-learning-challenges/) |
| [ImageCLEF 2016](../dataset-cards/r-8199174b7886c34a.md) | uncertain | unresolved | 0 | The organizer cancelled the 2016 X-ray classification subtask. No separate chest resource established. | [1](https://www.imageclef.org/2016/medical) |
| [RANZCR CLiP](../dataset-cards/r-4495369308418dbc.md) | linked annotations | partial | 14 | Article cohort. Challenge file partitions should be checked independently. | [1](https://proceedings.mlr.press/v227/hwang24a/hwang24a.pdf) [2](https://www.nature.com/articles/s41597-021-01066-8) [3](https://pubmed.ncbi.nlm.nih.gov/34711836/) |
| [CPCXR](../dataset-cards/r-a187c03981019787.md) | uncertain | unresolved | 0 | Chest candidate. Original labels, counts and provenance need source confirmation. |  |
| [CMB-CRC](../dataset-cards/r-163b5e01970b507f.md) | uncertain | unresolved | 0 | No authenticated chest-only release or denominator established. See original record. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93257955) |
| [Chest X-ray Imaging](../dataset-cards/r-92407a6812863e09.md) | uncertain | unresolved | 0 | Chest candidate. Original labels, counts and provenance need source confirmation. |  |
| [COVID-19 Chest X-ray DB](../dataset-cards/r-ef4624f72c9f17ce.md) | uncertain | unresolved | 0 | Chest candidate. Original labels, counts and provenance need source confirmation. |  |
| [APOLLO-5](../dataset-cards/r-730708513544dd78.md) | uncertain | unresolved | 0 | No authenticated chest-only release or denominator established. See original record. | [1](https://wiki.cancerimagingarchive.net/display/Public/APOLLO-5) |
| [CMB-LCA](../dataset-cards/r-15aa74b94a2a0db9.md) | uncertain | unresolved | 0 | Lung collection includes DX alongside other modalities. Exact projection anatomy is unverified. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93258420) |
| [AHOD0831](../dataset-cards/r-57157a76a16122eb.md) | uncertain | unresolved | 0 | Hodgkin lymphoma collection. CR or DX coding alone cannot establish an anatomical chest subset. | [1](https://www.cancerimagingarchive.net/collection/ahod0831/) |
| [ACRIN-NSCLC-FDG-PET (ACRIN 6668)](../dataset-cards/r-3d1c7df26234a722.md) | mixed collection | component_only | 0 | Lung archive includes CR and DX. Chest projection count unresolved. | [1](https://www.cancerimagingarchive.net/collection/acrin-nsclc-fdg-pet/) |
| [AHOD0831](../dataset-cards/r-93c95405f4c3e6a5.md) | uncertain | unresolved | 0 | Hodgkin lymphoma collection. CR or DX coding alone cannot establish an anatomical chest subset. | [1](https://www.cancerimagingarchive.net/collection/ahod0831/) |
| [RIDER Pilot](../dataset-cards/r-32f0f8fa6abd80d2.md) | mixed collection | component_only | 0 | Lung archive includes CR and DX. Study counts by projection unavailable. | [1](https://www.cancerimagingarchive.net/collection/rider-pilot/) |
| [ACRIN-NSCLC-FDG-PET (ACRIN 6668)](../dataset-cards/r-7fb470e87d8f7499.md) | mixed collection | component_only | 0 | Lung archive includes CR and DX. Chest projection count unresolved. | [1](https://www.cancerimagingarchive.net/collection/acrin-nsclc-fdg-pet/) |
| [AHOD0831](../dataset-cards/r-c7ee7033ac8e1999.md) | uncertain | unresolved | 0 | Hodgkin lymphoma collection. CR or DX coding alone cannot establish an anatomical chest subset. | [1](https://www.cancerimagingarchive.net/collection/ahod0831/) |
| [MATCH](../dataset-cards/r-83ed9fe4e5d8fc92.md) | phantom | component_only | 0 | Phantom projection data are outside the diagnostic film denominator. | [1](https://aapm.org/GrandChallenge/MATCH/) |
| [NHANES II X-ray](../dataset-cards/r-96f2b7b5b8fe014d.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [KNOAP2020](../dataset-cards/r-dd23ac8ba8f561e5.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [AASCE](../dataset-cards/r-a4007b977e56f074.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [MURA](../dataset-cards/r-29b55c75aa9e06d9.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [MIAS Mammography](../dataset-cards/r-c978b1b155026317.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [TCB-Challenge](../dataset-cards/r-bb2d3d8f7406c50e.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [Cephalometric X-ray Image](../dataset-cards/r-a6c8f316f3744b12.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [DENTEX](../dataset-cards/r-8e26574f23eb4d55.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [CL-Detection2023](../dataset-cards/r-71eadc71f7a28d0d.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [ISBI2023 CEPHA29](../dataset-cards/r-367769178ec35f3b.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [ARCADE](../dataset-cards/r-08556ee7794836d9.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [CoronARe](../dataset-cards/r-56b883b4e409fd57.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [VICTRE](../dataset-cards/r-760fdb5495ec5bd8.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [Knee Osteoarthritis Dataset](../dataset-cards/r-29e7ea4528258cac.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [RUS_CHN](../dataset-cards/r-3fd9559a71cdb8f6.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [RSNA Bone Age](../dataset-cards/r-b902ee374080d7d1.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [PENGWIN2024-Task2](../dataset-cards/r-b65b28d0056daddc.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [Tuberculosis Image](../dataset-cards/r-d40e8870ccd8929a.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [Learn2Reg NLST](../dataset-cards/r-b2aba8f511fdbb54.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [DICOM-LIDC-IDRI-Nodules](../dataset-cards/r-2825936c3afc2d8d.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [National Lung Screening Trial (NLST) 2D-Pathology](../dataset-cards/r-a9e61c2f00389070.md) | excluded | excluded | 0 | Imported scope identifies a different anatomical target, procedure or imaging modality. |  |
| [NIH four-finding adjudication](../dataset-cards/r-2794ded36d36ff0e.md) | linked annotations | partial | 12 | Three readers per image. Uncertainty permitted for nodule or mass and pneumothorax. | [1](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| [NIH PA expert test labels](../dataset-cards/r-a1fb7b3f6f8e435d.md) | linked annotations | partial | 12 | Three readers form the reference vote within a five-reader study. | [1](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| [CheXlocalize](../dataset-cards/r-19de5cc05fe484a2.md) | linked annotations | partial | 10 | Ten pathologies. Two reference readers and three independent benchmark readers. | [1](https://aimi.stanford.edu/datasets/chexlocalize) [2](https://github.com/rajpurkarlab/cheXlocalize) |
| [MS-CXR v0.1](../dataset-cards/r-46658e99671c7865.md) | linked annotations | fully_verified | 17 | Eight findings. Pairs do not count unique radiographs. | [1](https://physionet.org/content/ms-cxr/0.1/) |
| [MS-CXR-T v1.0.0](../dataset-cards/r-c3fa70e0084f34ae.md) | linked annotations | fully_verified | 17 | Five findings and three progression states. Subject counts concern the image benchmark. | [1](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| [CMB-LCA](../dataset-cards/r-42fded8d1bcb7458.md) | uncertain | unresolved | 0 | Lung collection includes DX alongside other modalities. Exact projection anatomy is unverified. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93258420) |
| [CMB-LCA](../dataset-cards/r-c334e71e65bb40f7.md) | uncertain | unresolved | 0 | Lung collection includes DX alongside other modalities. Exact projection anatomy is unverified. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93258420) |
| [CMB-LCA](../dataset-cards/r-f396338e698ca0f4.md) | uncertain | unresolved | 0 | Lung collection includes DX alongside other modalities. Exact projection anatomy is unverified. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93258420) |
| [CMB-LCA](../dataset-cards/r-0d8a2af2113048b6.md) | uncertain | unresolved | 0 | Lung collection includes DX alongside other modalities. Exact projection anatomy is unverified. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=93258420) |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-23fb0f88611320e3.md) | uncertain | unresolved | 0 | Mixed catalogue or projection candidate. No confirmed standalone chest radiograph denominator. | [1](https://www.cancerimagingarchive.net/collection/pseudo-phi-dicom-data/) |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-568b077ac981df1a.md) | uncertain | unresolved | 0 | Mixed catalogue or projection candidate. No confirmed standalone chest radiograph denominator. | [1](https://www.cancerimagingarchive.net/collection/pseudo-phi-dicom-data/) |
| [CPTAC-LSCC](../dataset-cards/r-ae4a89eeb373ae47.md) | uncertain | unresolved | 0 | Mixed catalogue or projection candidate. No confirmed standalone chest radiograph denominator. |  |
| [CPTAC-LSCC](../dataset-cards/r-f69661d44aa1e489.md) | uncertain | unresolved | 0 | Mixed catalogue or projection candidate. No confirmed standalone chest radiograph denominator. |  |
| [VinDr-SpineXR](../dataset-cards/r-b5b5359ebd8b8b45.md) | excluded | excluded | 0 | Spinal or volumetric acquisition outside the diagnostic chest radiograph screen. |  |
| [XPRESS2023](../dataset-cards/r-e438129205a3f103.md) | excluded | excluded | 0 | Spinal or volumetric acquisition outside the diagnostic chest radiograph screen. |  |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [MIMIC-CXR v2.0.0](https://physionet.org/content/mimic-cxr/2.0.0/) | PhysioNet description | studies | 227835 |
| [MIMIC-CXR-JPG v2.0.0](https://arxiv.org/pdf/1901.07042) | Abstract | studies | 227827 |
| [MIMIC-CXR-JPG v2.0.0](https://arxiv.org/pdf/1901.07042) | Processing denominator | reports | 227835 |
| [Chest ImaGenome v1.0.0](https://physionet.org/content/chest-imagenome/1.0.0/) | Automated frontal scene graphs | graphs | 242072 |
| [Chest ImaGenome v1.0.0](https://physionet.org/content/chest-imagenome/1.0.0/) | NLP input | reports | 217013 |
| [Chest ImaGenome v1.0.0](https://physionet.org/content/chest-imagenome/1.0.0/) | Box validation or correction | images | 1071 |
| [REFLACX v1.0.0](https://physionet.org/content/reflacx-xray-localization/1.0.0/) | Synchronized cases | readings | 3032 |
| [Eye Gaze Data for Chest X-rays](https://physionet.org/content/egd-cxr/1.0.0/) | Clinical selection | cases | 1083 |
| [MIMIC-Ext-MIMIC-CXR-VQA](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) | Question generation | templates | 48 |
| [CAD-Chest v1.0](https://physionet.org/content/cad-chest/1.0/) | All study IDs | studies | 227827 |
| [CAD-Chest v1.0](https://physionet.org/content/cad-chest/1.0/) | AP or PA | studies | 217982 |
| [CheXpert](https://arxiv.org/abs/1901.07031) | Validation | studies | 200 |
| [CheXpert](https://arxiv.org/abs/1901.07031) | Validation | readers | 3 |
| [CheXpert](https://arxiv.org/abs/1901.07031) | Test | studies | 500 |
| [CheXpert](https://arxiv.org/abs/1901.07031) | Test | readers | 5 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | Unique images in sections 3.1 and 3.2 | images | 223228 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | Table 1 comparison | images | 223462 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | Distinct study reports | reports | 187711 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | CheXbert | annotations | 187711 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | RadGraph impressions | annotations | 187575 |
| [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | RadGraph findings | annotations | 47328 |
| [PadChest](https://arxiv.org/pdf/1901.07441) | Initial pool | reports | 206222 |
| [PadChest](https://arxiv.org/pdf/1901.07441) | Matched subset | reports | 109931 |
| [PadChest](https://arxiv.org/pdf/1901.07441) | Matched DICOM pipeline | images | 160868 |
| [PadChest](https://arxiv.org/pdf/1901.07441) | Physician training subset | reports | 27593 |
| [PadChest](https://arxiv.org/abs/1901.07441) | Vocabulary | findings | 174 |
| [PadChest](https://arxiv.org/abs/1901.07441) | Differential vocabulary | diagnoses | 19 |
| [PadChest](https://arxiv.org/abs/1901.07441) | Anatomical vocabulary | locations | 104 |
| [PadChest-GR](https://arxiv.org/abs/2411.05085) | Total | studies | 4555 |
| [PadChest-GR](https://arxiv.org/abs/2411.05085) | Abnormal | studies | 3099 |
| [PadChest-GR](https://arxiv.org/abs/2411.05085) | Normal | studies | 1456 |
| [PadChest-GR](https://arxiv.org/abs/2411.05085) | Positive | sentences | 7037 |
| [PadChest-GR](https://arxiv.org/abs/2411.05085) | Negative | sentences | 3422 |
| [CheXmask v1.0.0](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) | Version 1.0.0 aggregate | masks | 657566 |
| [CheXmask](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) | Version 0.1 aggregate | masks | 676803 |
| [CXR-LT](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) | Total vocabulary | labels | 45 |
| [CXR-LT](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) | Expert reference subset | images | 406 |
| [ICG-CXR](https://arxiv.org/pdf/2503.23149) | Total | quadruples | 11439 |
| [ICG-CXR](https://arxiv.org/pdf/2503.23149) | MIMIC-CXR | quadruples | 7784 |
| [ICG-CXR](https://arxiv.org/pdf/2503.23149) | CheXpert Plus | quadruples | 3655 |
| [ChestMNIST v1](https://medmnist.com/v1) | Training | images | 78468 |
| [ChestMNIST v1](https://medmnist.com/v1) | Validation | images | 11219 |
| [ChestMNIST v1](https://medmnist.com/v1) | Test | images | 22433 |
| [PneumoniaMNIST v1](https://medmnist.com/v1) | Training | images | 4708 |
| [PneumoniaMNIST v1](https://medmnist.com/v1) | Validation | images | 524 |
| [PneumoniaMNIST v1](https://medmnist.com/v1) | Test | images | 624 |
| [Pneumothorax Masks X-Ray](https://www.kaggle.com/vbookshelf/pneumothorax-chest-xray-images-and-masks) | Including negative cases | masks | 12047 |
| [Chest X-ray PA Dataset](https://data.mendeley.com/datasets/jctsfj2sfn/1) | COVID sources | images | 613 |
| [Chest X-ray PA Dataset](https://data.mendeley.com/datasets/jctsfj2sfn/1) | Previously augmented | images | 912 |
| [Chest X-ray PA Dataset](https://data.mendeley.com/datasets/jctsfj2sfn/1) | Pneumonia | images | 1525 |
| [Chest X-ray PA Dataset](https://data.mendeley.com/datasets/jctsfj2sfn/1) | Normal | images | 1525 |
| [RSNA Pneumonia Detection](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) | Selection | radiographs | 30000 |
| [RSNA Pneumonia Detection](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) | PA | radiographs | 16248 |
| [RSNA Pneumonia Detection](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) | AP | radiographs | 13752 |
| [RSNA Pneumonia Detection](https://www.rsna.org/education/ai-resources-and-training/-/media/Files/RSNA/Education/AI%20resources%20and%20training/AI%20image%20challenge/RSNA-2018-Pneumonia-Detection-Challenge-Dataset-Description.ashx?hash=8331DDFA52AA5EE9C3C99B5983BB680D7BD2ABBF&la=en) | Test | radiographs | 4527 |
| [NODE21](https://node21.grand-challenge.org/Data/) | Training | images | 4882 |
| [NODE21](https://node21.grand-challenge.org/Data/) | Training positive | images | 1134 |
| [NODE21](https://node21.grand-challenge.org/Data/) | Training | nodules | 1476 |
| [NODE21](https://node21.grand-challenge.org/Data/) | Training negative | images | 3748 |
| [COVIDGR](https://github.com/ari-dasci/OD-covidgr) | COVID positive | images | 426 |
| [COVIDGR](https://github.com/ari-dasci/OD-covidgr) | Negative | images | 426 |
| [JSRT](https://pubmed.ncbi.nlm.nih.gov/10628457/) | With nodule | radiographs | 154 |
| [JSRT](https://pubmed.ncbi.nlm.nih.gov/10628457/) | Without nodule | radiographs | 93 |
| [MIDRC-RICORD-1c](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) | TCIA release | studies | 998 |
| [MIDRC-RICORD-1c](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=70230281) | DICOM table | images | 1257 |
| [VinDr-PCXR](https://physionet.org/content/vindr-pcxr/1.0.0/) | Training | studies | 7728 |
| [VinDr-PCXR](https://physionet.org/content/vindr-pcxr/1.0.0/) | Test | studies | 1397 |
| [VinDr-CXR](https://physionet.org/content/vindr-cxr/1.0.0/) | Training | images | 15000 |
| [VinDr-CXR](https://physionet.org/content/vindr-cxr/1.0.0/) | Test | images | 3000 |
| [SZ-CXR](https://arxiv.org/pdf/1803.01199) | TB present | images | 336 |
| [SZ-CXR](https://arxiv.org/pdf/1803.01199) | TB absent | images | 326 |
| [RANZCR CLiP](https://pubmed.ncbi.nlm.nih.gov/34711836/) | Image level | annotations | 50612 |
| [RANZCR CLiP](https://pubmed.ncbi.nlm.nih.gov/34711836/) | Additional manual annotations | annotations | 17999 |
| [NIH four-finding adjudication](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) | Validation | images | 2412 |
| [NIH four-finding adjudication](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) | Test | images | 1962 |
| [CheXlocalize](https://aimi.stanford.edu/datasets/chexlocalize) | Validation | images | 234 |
| [CheXlocalize](https://aimi.stanford.edu/datasets/chexlocalize) | Validation | patients | 200 |
| [CheXlocalize](https://aimi.stanford.edu/datasets/chexlocalize) | Test | images | 668 |
| [CheXlocalize](https://aimi.stanford.edu/datasets/chexlocalize) | Test | patients | 500 |
| [MS-CXR v0.1](https://physionet.org/content/ms-cxr/0.1/) | Image and sentence | pairs | 1162 |
| [MS-CXR v0.1](https://physionet.org/content/ms-cxr/0.1/) | Reviewed or edited | pairs | 1026 |
| [MS-CXR v0.1](https://physionet.org/content/ms-cxr/0.1/) | Newly drawn boxes | pairs | 136 |
| [MS-CXR-T v1.0.0](https://physionet.org/content/ms-cxr-t/1.0.0/) | Progression | samples | 1326 |
| [MS-CXR-T v1.0.0](https://physionet.org/content/ms-cxr-t/1.0.0/) | Progression | subjects | 800 |
| [MS-CXR-T v1.0.0](https://physionet.org/content/ms-cxr-t/1.0.0/) | Sentence similarity | pairs | 361 |

## Subsequent research uses

| Source | Documented use |
|---|---|
| MIMIC-CXR v2.0.0 | [Structured image classification](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| MIMIC-CXR v2.0.0 | [Uncertainty annotation](https://physionet.org/content/cad-chest/1.0/) |
| MIMIC-CXR v2.0.0 | [Localized scene graphs](https://physionet.org/content/chest-imagenome/1.0.0/) |
| MIMIC-CXR v2.0.0 | [Attention and localization](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| MIMIC-CXR v2.0.0 | [Reader behaviour modelling](https://physionet.org/content/egd-cxr/1.0.0/) |
| MIMIC-CXR v2.0.0 | [Rare disease mining](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| MIMIC-CXR v2.0.0 | [Counterfactual generation](https://arxiv.org/pdf/2503.23149) |
| MIMIC-CXR v2.0.0 | [Localized vision-language learning](https://physionet.org/content/ms-cxr/0.1/) |
| MIMIC-CXR-JPG v2.0.0 | [Visual question answering](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| MIMIC-CXR-JPG v2.0.0 | [Long-tailed recognition](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) |
| MIMIC-CXR-JPG v2.0.0 | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| MIMIC-CXR-JPG v2.0.0 | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| Chest ImaGenome v1.0.0 | [Visual question answering](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| Chest ImaGenome v1.0.0 | [Phrase grounding](https://physionet.org/content/ms-cxr/0.1/) |
| Chest ImaGenome v1.0.0 | [Progression classification](https://physionet.org/content/ms-cxr-t/1.0.0/) |
| ChestX-ray8 (CVPR paper) | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| ChestX-ray8 (CVPR paper) | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| NIH Chest X-ray 14 | [Lesion delineation](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) |
| NIH Chest X-ray 14 | [Compact classification benchmark](https://arxiv.org/pdf/2010.14925) |
| NIH Chest X-ray 14 | [Three-class classification](https://data.mendeley.com/datasets/jctsfj2sfn/1) |
| NIH Chest X-ray 14 | [Nodule detection and generation](https://node21.grand-challenge.org/Data/) |
| NIH Chest X-ray 14 | [CheXNet pneumonia detection](https://arxiv.org/abs/1711.05225) |
| NIH Chest X-ray 14 | [Device position assessment](https://www.nature.com/articles/s41597-021-01066-8) |
| NIH Chest X-ray 14 | [Reference standard evaluation](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
| CheXpert | [Image and report modelling](https://arxiv.org/pdf/2405.19538) |
| CheXpert | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| CheXpert | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| CheXpert | [Saliency evaluation](https://github.com/rajpurkarlab/cheXlocalize) |
| CheXpert Plus | [Counterfactual generation](https://arxiv.org/pdf/2503.23149) |
| PadChest | [Grounded report generation](https://arxiv.org/abs/2411.05085) |
| PadChest | [Nodule detection and generation](https://node21.grand-challenge.org/Data/) |
| PadChest | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| PadChest | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| Chest X-ray | [Three-class classification](https://data.mendeley.com/datasets/jctsfj2sfn/1) |
| JSRT | [Nodule detection and generation](https://node21.grand-challenge.org/Data/) |
| VinDr-CXR | [Competition detection](https://physionet.org/content/vindr-cxr/1.0.0/) |
| VinDr-CXR | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) |
| VinDr-CXR | [Automated anatomical segmentation](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) |
| SIIM-ACR Pneumothorax Seg | [Mask segmentation](https://www.kaggle.com/vbookshelf/pneumothorax-chest-xray-images-and-masks) |
| NIH four-finding adjudication | [Normality assessment](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) |
