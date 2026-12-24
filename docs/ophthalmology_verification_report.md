# Ophthalmology verification audit

[Evolution](ophthalmology_evolution.md) · [Field evidence](../data/exports/ophthalmology_verified.jsonl) · [Changes](../data/exports/ophthalmology_corrections.csv) · [Lineage](../data/exports/ophthalmology_lineage.jsonl) · [Statistics](../analysis/ophthalmology/statistics.json)

Screened 135 imported JSON rows representing 129 release records. README copies are excluded from the denominator. The scope includes all Fundus Photography and OCT entries, cross-category matches by title, anatomy or condition, and coalesced occurrences of the same records.

**86 partial reviews, 42 unresolved, 1 excluded, 0 fully verified.** A partial review establishes individual fields only. 86 records have 272 changed field comparisons including terminology normalization, missing values and exclusions. 19 releases have 47 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/ophthalmology_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. Candidate, mixed and component records carry context separately from verified fields. Adjacent material includes eye attributes and cell cultures. The excluded OCT entry images the esophagus.

Read counts at the stated level. A participant may contribute two eyes, repeated visits, multiple volumes and many slices. A mask can encode many structures. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| Fundus Photography | 71 |
| OCT | 19 |
| 3D Other Datasets | 12 |
| Video Datasets | 10 |
| Infrared | 6 |
| Microscopy | 4 |
| Others | 4 |
| CT Datasets | 2 |
| Histopathology | 2 |
| 3D CT Datasets | 2 |
| X-ray Datasets | 1 |
| Dermoscopy | 1 |
| Ultrasound | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 30 |
| release_year | 17 |
| medical_specialty | 79 |
| anatomical_region | 81 |
| disease | 55 |
| imaging_modality | 81 |
| number_of_patients | 10 |
| number_of_images | 38 |
| number_of_volumes | 3 |
| number_of_frames | 0 |
| number_of_videos | 4 |
| input_structure | 82 |
| output_structure | 75 |
| annotation_type | 75 |
| annotation_granularity | 61 |
| original_tasks | 79 |
| original_data_source | 6 |
| subsequent_tasks | 6 |
| access_type | 16 |
| licence | 17 |
| dataset_name | 6 |
| representation | 1 |
| supervision | 2 |
| target_capabilities | 2 |
| sample_representation | 1 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [OCT2017](../dataset-cards/r-ea9284da6ec5d9a0.md) | ophthalmology | partial | 11 | Kaggle revision 1 dates the distribution. The card calls 84495 files X-rays despite listing OCT classes. Count withheld. The Mendeley parent licence is separate. | [1](https://www.kaggle.com/api/v1/datasets/view/paultimothymooney/kermany2018) [2](https://data.mendeley.com/datasets/rscbjbr9sj/3) |
| [Retinal OCT - C8](../dataset-cards/r-50dc9596fc4284d3.md) | ophthalmology | partial | 12 | Kaggle revision 1 dates the distribution. Eight classes with 3000 images per class. | [1](https://www.kaggle.com/api/v1/datasets/view/obulisainaren/retinal-oct-c8) [2](https://americaspg.com/journal/28/article/4116/html) |
| [iChallenge - AGE19](../dataset-cards/r-b0ac4b8a57604530.md) | ophthalmology | partial | 12 | Angle classification · Scleral spur localization | [1](https://pubmed.ncbi.nlm.nih.gov/32896781/) [2](https://age.grand-challenge.org/Details/) |
| [DRAC22](../dataset-cards/r-a651904e592f1d64.md) | ophthalmology | partial | 11 | 611 grading training images are a subset of 665 quality training images. The collection comprises 1103 images. | [1](https://arxiv.org/pdf/2304.02389) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10895115/) |
| [iChallenge - GOALS](../dataset-cards/r-fcd7196e735c47d0.md) | ophthalmology | partial | 12 | Imported GON3 link suspended. Matched by GOALS name. | [1](https://ieeexplore.ieee.org/abstract/document/11686259/) |
| [Eye OCT Datasets](../dataset-cards/r-359c53fd984fef3c.md) | candidate | unresolved | 0 | Noor cohort has 148 volumes. Confirm Tianchi identity. | [1](https://www.nature.com/articles/s41598-025-19286-y) |
| [APTOS-2021](../dataset-cards/r-8e1af5c19151b12b.md) | candidate | unresolved | 0 | Competition scope. Confirm Tianchi distribution. | [1](https://pubmed.ncbi.nlm.nih.gov/41564632/) |
| [APTOS Cross-Country Datasets_stage1](../dataset-cards/r-01317e664138f8f8.md) | candidate | unresolved | 0 | Study references Tianchi 127971. Stage-specific cohort unavailable. | [1](https://www.mdpi.com/2079-9292/13/18/3701) |
| [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) | mixed | unresolved | 0 | MedMNIST v1 eye subsets only. | [1](https://medmnist.com/v1) |
| [Canada OCT Retinal Images (Subset)](../dataset-cards/r-db8897673fcba26b.md) | candidate | unresolved | 0 | DOI metadata establishes a manual segmentation deposit but not the anatomical scope. | [1](https://api.datacite.org/dois/10.5683/SP/UIOXXK) |
| [SinaFarsiu-002-Fang_TMI_2013](../dataset-cards/r-4a0733a6c6cbac70.md) | ophthalmology | partial | 10 | Includes human and mouse data. Research use only. | [1](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-003-Fang_BOE_2012](../dataset-cards/r-bcc8fc2e71895678.md) | ophthalmology | partial | 10 |  Research use only. | [1](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-008-Chiu_BOE_2012](../dataset-cards/r-d9b3311a2b2077a2.md) | ophthalmology | partial | 9 | Cell segmentation | [1](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-009-Chiu_BOE_2013](../dataset-cards/r-7cad4ac94030afbd.md) | ophthalmology | partial | 10 | Cone segmentation | [1](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm) [2](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-010-Rabbani_IOVS_2014](../dataset-cards/r-c9cddc85e5bbecfc.md) | ophthalmology | partial | 10 | Leakage segmentation | [1](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-012-Estrada_TMI_2015](../dataset-cards/r-8fb6370a4e52e363.md) | ophthalmology | partial | 9 | Artery and vein classification | [1](https://people.duke.edu/~sf59/software.html) |
| [SinaFarsiu-013-Estrada_PAMI_2015](../dataset-cards/r-4d390dad71fd9df5.md) | mixed | unresolved | 0 | Retinal component only. Paper also includes plant and synthetic trees. | [1](https://people.duke.edu/~sf59/Estrada_PAMI_2015_dataset.htm) |
| [SinaFarsiu-018-Yang_BOE_2021](../dataset-cards/r-0c1c7c7653810ced.md) | excluded | excluded | 4 | Excluded. Human esophagus. | [1](https://people.duke.edu/~sf59/Yang_BOE_2021.htm) |
| [APTOS Cross-Country Datasets_stage2](../dataset-cards/r-f8aabd6d68d555b6.md) | candidate | unresolved | 0 | Study references Tianchi 127971. Stage-specific cohort unavailable. | [1](https://www.mdpi.com/2079-9292/13/18/3701) |
| [RAVIR](../dataset-cards/r-2fafa0f2bd419d3e.md) | ophthalmology | partial | 9 | Artery and vein segmentation | [1](https://ravir.grand-challenge.org/) |
| [MRL Eye Glasses cls](../dataset-cards/r-664ebf8d625cc24f.md) | adjacent | partial | 7 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [MRL Eye Eye state cls](../dataset-cards/r-b3a55f87b0a7aa22.md) | adjacent | partial | 8 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [MRL Eye Reflections cls](../dataset-cards/r-1e9b93948edf6add.md) | adjacent | partial | 7 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [MRL Eye Image quality cls](../dataset-cards/r-304d2b4fd4bec6af.md) | adjacent | partial | 7 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [MRL Eye Sensor type cls](../dataset-cards/r-d5f3ce7404774afd.md) | adjacent | partial | 7 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | mixed | unresolved | 0 | MedMNIST v1 eye subsets only. | [1](https://medmnist.com/v1) |
| [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) | mixed | unresolved | 0 | MedMNIST v1 eye subsets only. | [1](https://medmnist.com/v1) |
| [DRISHTI-GS](../dataset-cards/r-6925dbdd2667505e.md) | ophthalmology | partial | 13 | 50 training and 51 test. Registration for test ground truth. | [1](https://cvit.iiit.ac.in/projects/mip/drishti-gs/mip-dataset2/Home.php) |
| [CHASE](../dataset-cards/r-7a858910acc10812.md) | ophthalmology | partial | 9 | 14 children, both eyes. CHASE-AV adds vessel types. Do not assign those labels to CHASE_DB1. | [1](https://researchinnovation.kingston.ac.uk/en/datasets/chase-av-retinal-vessel-reference-dataset/) |
| [STARE](../dataset-cards/r-b8239ab07b391f5c.md) | ophthalmology | partial | 10 | Vessel segmentation · Disease recognition | [1](http://cecas.clemson.edu/~ahoover/stare/) |
| [DRIVE](../dataset-cards/r-954f3a162f6b93f7.md) | ophthalmology | partial | 12 | 20 training and 20 test. | [1](https://drive.grand-challenge.org/) [2](https://doi.org/10.1109/tmi.2004.825627) |
| [IDRID2018](../dataset-cards/r-a0f05358a148ebb9.md) | ophthalmology | partial | 10 | No addition across tasks. | [1](https://idrid.grand-challenge.org/Data/) |
| [EyePACS](../dataset-cards/r-eb71e1452edc45ad.md) | candidate | unresolved | 0 | Later study used 88702 images from 44351 patients for model comparisons. Not a release census. | [1](https://pubmed.ncbi.nlm.nih.gov/36405815/) |
| [DRHAGIS](../dataset-cards/r-640257d52edb9a03.md) | ophthalmology | partial | 12 | Vessel segmentation | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5299858/) |
| [ODIR](../dataset-cards/r-505ddea917ce62db.md) | ophthalmology | partial | 11 | Bilateral photographs with age and diagnostic keywords. | [1](https://odir2019.grand-challenge.org/dataset/) |
| [RIADD (RFMiD)](../dataset-cards/r-c2eb9e28a83c3de5.md) | ophthalmology | partial | 12 | 46 conditions. | [1](https://www.mdpi.com/2306-5729/6/2/14) |
| [MESSIDOR-2](../dataset-cards/r-7cc57b5cc6ff2bc8.md) | ophthalmology | partial | 8 | 874 examinations. Examination count does not establish patient count. | [1](https://www.adcis.net/en/third-party/messidor2/?highlight=messidor) |
| [iChallenge-ADAM](../dataset-cards/r-9a90c50578601cf4.md) | ophthalmology | partial | 12 | AMD classification · Disc segmentation · Fovea localization · Lesion detection and segmentation | [1](https://arxiv.org/abs/2202.07983) [2](https://doi.org/10.1109/tmi.2022.3172773) |
| [AIROGS](../dataset-cards/r-a9fe40ff7d23f223.md) | ophthalmology | partial | 9 | Around 113000 images from approximately 60000 patients. Approximate numbers only. | [1](https://pubmed.ncbi.nlm.nih.gov/37713220/) |
| [DiaRetDB](../dataset-cards/r-605d3c40effc1609.md) | candidate | unresolved | 0 | DIARETDB1 candidate based on 89 images. Generic portal does not identify edition. | [1](https://webpages.tuni.fi/vision/public_data/publications/bmvc2007_diaretdb1.pdf) |
| [HRF](../dataset-cards/r-e17ceb4746f8056c.md) | ophthalmology | partial | 4 | Imported link targets healthy archive only. Full HRF count withheld. | [1](https://www5.informatik.uni-erlangen.de/research/data/fundus-images/) |
| [iChallenge-PALM19](../dataset-cards/r-cf94cb02349e5df8.md) | ophthalmology | partial | 12 | Myopia classification · Disc segmentation · Fovea localization · Lesion segmentation | [1](https://pubmed.ncbi.nlm.nih.gov/38245589/) |
| [Retina Fundus Image Reg.](../dataset-cards/r-426460e10c1b1a8a.md) | candidate | unresolved | 0 | FIRE candidate has 134 image pairs. Tianchi mirror equivalence unconfirmed. | [1](https://users.ics.forth.gr/~zabulis/42-533-1-PB.pdf) |
| [APTOS-2019](../dataset-cards/r-162641b2cefe7bb2.md) | candidate | unresolved | 0 | Kaggle counterpart studied. Tianchi mirror identity unconfirmed. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13103242/) |
| [DeepDR-Task1](../dataset-cards/r-1731f3da2a5f58dc.md) | ophthalmology | partial | 13 | Regular subset only. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/) [2](https://pubmed.ncbi.nlm.nih.gov/35755875/) |
| [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) | unresolved | unresolved | 0 | ImageCLEF medical task catalogue does not establish an isolated ophthalmic subset. | [1](https://www.imageclef.org/2016/medical) |
| [RITE](../dataset-cards/r-bf97266205240665.md) | ophthalmology | partial | 11 | 40 DRIVE sets, 20 per split. | [1](https://eye.medicine.uiowa.edu/rite-dataset) |
| [GAMMA (Task1, CFP)](../dataset-cards/r-f0ed1f42177a7d79.md) | component | unresolved | 0 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) |
| [RIM-ONE](../dataset-cards/r-b22051abc7ce6881.md) | candidate | unresolved | 0 | Check legacy edition against DL repartition. | [1](https://github.com/miag-ull/rim-one-dl/blob/master/README.md) |
| [APTOS 2019 Blindness Det.](../dataset-cards/r-69a2f7ebf8b2f539.md) | candidate | unresolved | 0 | Later analysis reports 3662 training and 1928 test samples. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13103242/) |
| [Glaucoma Detection](../dataset-cards/r-082eea23f581b088.md) | ophthalmology | partial | 7 | Glaucoma detection | [1](https://www.kaggle.com/api/v1/datasets/view/sshikamaru/glaucoma-detection) |
| [ACRIMA](../dataset-cards/r-f3833e5e5430c1d8.md) | ophthalmology | partial | 12 | 396 glaucoma and 309 normal. | [1](https://link.springer.com/article/10.1186/s12938-019-0649-y) |
| [AO-SLO Photoreceptor Seg.](../dataset-cards/r-4c2c1bbd14edbf87.md) | ophthalmology | partial | 10 | Cone segmentation | [1](https://people.duke.edu/~sf59/Chiu_BOE_2013_dataset.htm) [2](https://people.duke.edu/~sf59/software.html) |
| [Arteriovenous Nicking](../dataset-cards/r-e2962ee398aee872.md) | candidate | unresolved | 0 | Paper located. Portal sample denominator unresolved. | [1](https://www.researchgate.net/publication/257602352_Automated_quantification_of_retinal_arteriovenous_nicking_from_colour_fundus_images) |
| [Retina](../dataset-cards/r-6d21c2bc70149f89.md) | ophthalmology | partial | 3 | Kaggle listing is titled cataract dataset. | [1](https://www.kaggle.com/api/v1/datasets/view/jr2ngb/cataractdataset) |
| [Yangxi](../dataset-cards/r-f91216012d37cfd4.md) | ophthalmology | partial | 10 | Laterality classification | [1](https://api.datacite.org/dois/10.5281/zenodo.3393265) |
| [William Hoyt](../dataset-cards/r-4be77cf410f5c110.md) | ophthalmology | partial | 1 | Hoyt neuro-ophthalmology collection includes optic disc disorders. Subset size unconfirmed. | [1](https://novel.utah.edu/collection/william-f-hoyt/) |
| [Vampire](../dataset-cards/r-283d11d6e8777826.md) | candidate | unresolved | 0 | Subsequent work describes eight ultra-widefield angiogram frames. | [1](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-ipr.2019.0969) |
| [Retinal Fundus Imgs for Glaucoma](../dataset-cards/r-9772437bc4a9aaa0.md) | candidate | unresolved | 0 | RIGA paper reports 750 images including 460 from MESSIDOR. Repository mapping remains uncertain. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5602618/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618278/) |
| [RetinaCheck (IOSTAR)](../dataset-cards/r-eaf9b7f468f2096b.md) | ophthalmology | partial | 10 | Contact maintainers for download. | [1](http://www.retinacheck.org/download-iostar-retinal-vessel-segmentation-dataset) |
| [Ophthalmic Slit Lamp](../dataset-cards/r-249d7a16ba443f7c.md) | ophthalmology | partial | 5 | Temporal slit lamp sequence. | [1](https://api.figshare.com/v2/articles/6883823) |
| [Miles Iris](../dataset-cards/r-32d1dc800dbf9271.md) | candidate | unresolved | 0 | Review reports 832 external iris photographs versus 833 imported. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618278/) |
| [JSIEC](../dataset-cards/r-32f6cf67dc9a0291.md) | ophthalmology | partial | 14 | Classification | [1](https://www.kaggle.com/api/v1/datasets/view/linchundan/fundusimage1000) |
| [INSPIRE (Stereo)](../dataset-cards/r-89246e0cbd3d0ab5.md) | ophthalmology | partial | 8 | Depth estimation (30 stereo sets) | [1](https://eye.medicine.uiowa.edu/inspire-datasets) |
| [INSPIRE (AVR)](../dataset-cards/r-fb7204ac4ec60d6b.md) | ophthalmology | partial | 10 | Arteriovenous ratio estimation | [1](https://eye.medicine.uiowa.edu/inspire-datasets) |
| [HRF Quality Assessment](../dataset-cards/r-99e448f0c2a8f504.md) | ophthalmology | partial | 9 | 18 same-eye pairs from 18 subjects. | [1](https://www5.informatik.uni-erlangen.de/research/data/fundus-images/) |
| [HRF Segmentation](../dataset-cards/r-25c66e13f331dfe6.md) | ophthalmology | partial | 10 | 15 healthy, 15 DR and 15 glaucoma. | [1](https://www5.informatik.uni-erlangen.de/research/data/fundus-images/) |
| [iChallenge-REFUGE2](../dataset-cards/r-b7e54a932ac9380b.md) | candidate | unresolved | 0 | Challenge plan. Confirm final distribution. | [1](https://refuge.grand-challenge.org/Home2020/) |
| [GAMMA](../dataset-cards/r-339b294844a40af0.md) | component | unresolved | 0 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) |
| [OIA-ODIR](../dataset-cards/r-359af68eb3b29c98.md) | ophthalmology | partial | 10 | Multi-label classification | [1](https://odir2019.grand-challenge.org/dataset/) |
| [VARPA](../dataset-cards/r-86c1c8f5542d548b.md) | candidate | unresolved | 0 | VICAVR has 58 images. Generic VARPA page lists several datasets. | [1](https://www.varpa.org/research/ophtalmology.html) |
| [ORVS](../dataset-cards/r-aa2297333de76f68.md) | candidate | unresolved | 0 | Secondary directory lists 42 training and 7 test images. | [1](https://github.com/openmedlab/Awesome-Medical-Dataset/blob/main/resources/ORVS.md) |
| [Retinal Img Quality Assess](../dataset-cards/r-757799858dbfd6af.md) | candidate | unresolved | 0 | Study describes 216 images. Mirror identity uncertain. | [1](https://pubmed.ncbi.nlm.nih.gov/24718384/) |
| [iChallenge-GAMMA_3D-OCT](../dataset-cards/r-4889aa3291896742.md) | component | unresolved | 0 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) |
| [DeepDR-Task2](../dataset-cards/r-e188f4b50c98c62d.md) | ophthalmology | partial | 11 | Quality assessment | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/) [2](https://pubmed.ncbi.nlm.nih.gov/35755875/) |
| [DeepDR-Task3](../dataset-cards/r-2116beb38e1f750a.md) | ophthalmology | partial | 13 | Ultra-widefield subset only. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/) [2](https://pubmed.ncbi.nlm.nih.gov/35755875/) |
| [MMAC2023](../dataset-cards/r-5f48f8a8f81fa7f8.md) | candidate | unresolved | 0 | Participant solutions also use DDR data. Do not transfer training totals. | [1](https://github.com/FDU-VTS/MMAC) |
| [RFMiD 2.0](../dataset-cards/r-cd8cb890c04a5025.md) | ophthalmology | partial | 11 | 51 diseases. | [1](https://api.datacite.org/dois/10.5281/zenodo.7505822) |
| [MuReD](../dataset-cards/r-8217e7dab772088d.md) | ophthalmology | partial | 12 | Reprocessed ARIA, STARE and RFMiD images. | [1](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) |
| [Retinal Vessel Tortuosity](../dataset-cards/r-4a10d46aee827dc3.md) | candidate | unresolved | 0 | 30 arteries and 30 veins independently ordered. | [1](https://www.research.unipd.it/handle/11577/2488094) |
| [ImageCLEF 2016](../dataset-cards/r-56e284a2d3cb76bb.md) | unresolved | unresolved | 0 | Missing link. ImageCLEF title alone is insufficient. |  |
| [PARAGUAY](../dataset-cards/r-76c50c1a873aa421.md) | unresolved | unresolved | 0 | Zenodo 3872227 unresolved. Geography alone does not identify a collection. |  |
| [BEH](../dataset-cards/r-07701c87e4451a31.md) | ophthalmology | partial | 11 | Authors describe a private collection. Code access does not establish data rights. | [1](https://github.com/mirtanvirislam/Deep-Learning-Based-Glaucoma-Detection-with-Cropped-Optic-Cup-and-Disc-and-Blood-Vessel-Segmentation) |
| [BiDR](../dataset-cards/r-d148f58bb3610e33.md) | ophthalmology | partial | 4 | Disease identification | [1](https://www.kaggle.com/api/v1/datasets/view/pkdarabi/diagnosis-of-diabetic-retinopathy) |
| [HarvardGlaucoma](../dataset-cards/r-0ed4fc4bb870e9c1.md) | unresolved | unresolved | 0 | Dataverse DOI 2EVN4B unresolved. Other Harvard glaucoma releases are not interchangeable. |  |
| [FUND](../dataset-cards/r-0deb8af0c94a09e1.md) | unresolved | unresolved | 0 | No homepage or distinctive collection name supplied. |  |
| [LAG](../dataset-cards/r-7d7dfa06de8533ea.md) | ophthalmology | partial | 11 | Suspicion labels. Check availability of subsets separately. | [1](https://github.com/smilell/AG-CNN) |
| [DHRF](../dataset-cards/r-398d0dc6141a0360.md) | ophthalmology | partial | 6 |  | [1](https://www.kaggle.com/api/v1/datasets/view/nikkich9/derbi-hackathon-retinal-fundus-image-dataset) |
| [E-ophta](../dataset-cards/r-6400aff83b2a6ca6.md) | ophthalmology | partial | 10 | Exudate detection (47 positive and 35 negative images) · Microaneurysm detection (148 positive and 233 negative images) | [1](https://www.adcis.net/en/third-party/e-ophtha/) |
| [FIVES](../dataset-cards/r-cc7d2ea7a537c89a.md) | ophthalmology | partial | 12 | Four groups of 200 including controls. | [1](https://www.nature.com/articles/s41597-022-01564-3) |
| [OcularD](../dataset-cards/r-d447d6e83fd2ca5d.md) | candidate | unresolved | 0 | Linked study uses ODIR. No independent cohort established. | [1](https://www.nature.com/articles/s41598-024-84922-y) |
| [PAPILA](../dataset-cards/r-8c6be91eb6a090e8.md) | ophthalmology | partial | 15 | Paired eyes with clinical tables. | [1](https://www.nature.com/articles/s41597-022-01388-1.pdf) [2](https://api.datacite.org/dois/10.6084/m9.figshare.14798004.v1) |
| [Papilledema](../dataset-cards/r-1d47c6f0b60c961f.md) | ophthalmology | partial | 5 | Pseudopapilledema identification | [1](https://www.kaggle.com/api/v1/datasets/view/shashwatwork/identification-of-pseudopapilledema) |
| [ROD](../dataset-cards/r-1a9dbdfa54b927b0.md) | ophthalmology | partial | 4 |  | [1](https://www.kaggle.com/api/v1/datasets/view/gracemariabinu/retinal-occlusion-dataset) |
| [ToxoFundus](../dataset-cards/r-e27cbb2c8f76a32d.md) | candidate | unresolved | 0 | Original Zenodo release has masks. Kaggle packaging unconfirmed. | [1](https://zenodo.org/records/13883485) |
| [GAMMA (Task3, CFP)](../dataset-cards/r-03f5f4fa95538833.md) | component | unresolved | 0 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) |
| [iChallenge-GAMMA_2D-Fundus](../dataset-cards/r-6741918293108eb3.md) | component | unresolved | 0 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) |
| [nanni2016texture](../dataset-cards/r-a4d4dea21be1c566.md) | adjacent | partial | 10 | Cultured cells, not patient photographs. | [1](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399) |
| [Corneal Endothelial Cell](../dataset-cards/r-81cb4f93b32526d7.md) | ophthalmology | partial | 11 | 61 ungradable images. | [1](https://www.nature.com/articles/s41598-019-41034-2) |
| [Corneal Nerve](../dataset-cards/r-494767e017d26e20.md) | candidate | unresolved | 0 | Later publication describes 90 evaluation images. Edition unconfirmed. | [1](https://www.research.unipd.it/retrieve/7ac816d4-3f32-4045-b6f3-c77ce47bf8df/s11760-023-02790-x.pdf) |
| [Corneal Nerve Tortuosity](../dataset-cards/r-ef9acf961f1b047f.md) | ophthalmology | partial | 11 | Nerve tortuosity grading | [1](https://pubmed.ncbi.nlm.nih.gov/21775658/) |
| [ROSE](../dataset-cards/r-169647254adaf6ab.md) | ophthalmology | partial | 16 | ROSE-1 has 117 angiograms from 39 subjects. ROSE-2 has 112 angiograms from 112 eyes. Combined patient count unknown. Training/test splits are 90/27 and 90/22 respectively. | [1](https://arxiv.org/abs/2007.05201) [2](https://api.datacite.org/dois/10.5281/zenodo.12775880) |
| [MRL Eye Gender](../dataset-cards/r-3bd75d86e26f9cbd.md) | adjacent | partial | 7 | Shared infrared collection of 37 people. Imported task is a metadata attribute, not a diagnosis. | [1](https://mrl.cs.vsb.cz/eyedataset.html) |
| [RFMiD](../dataset-cards/r-e34c0bfb94c4a35c.md) | ophthalmology | partial | 12 | Disease risk classification · Disease identification | [1](https://www.mdpi.com/2306-5729/6/2/14) |
| [Chaksu](../dataset-cards/r-8f66fa724983b5eb.md) | ophthalmology | partial | 15 | Disc and cup segmentation · Glaucoma assessment | [1](https://www.nature.com/articles/s41597-023-01943-4) [2](https://api.datacite.org/dois/10.6084/m9.figshare.20123135) |
| [PDDCA](../dataset-cards/r-8f814eb935b6a20a.md) | mixed | unresolved | 0 | Mixed head and neck CT. Includes optic nerves and chiasm. | [1](https://www.imagenglab.com/newsite/pddca/) |
| [Head and Neck Auto Segmentation Challenge](../dataset-cards/r-9473ba5d2d58c8f1.md) | mixed | unresolved | 0 | Mixed head and neck challenge. | [1](https://www.imagenglab.com/newsite/pddca/) |
| [RETOUCH](../dataset-cards/r-191eef62af0de7ea.md) | ophthalmology | partial | 13 | 70 training volumes. Macula centered. | [1](https://optima.meduniwien.ac.at/wp-content/uploads/2021/12/2019_HBogunovic_RETOUCH_IEEETransactions_preprint.pdf) |
| [ROCC](../dataset-cards/r-b0c2eec71691c428.md) | ophthalmology | partial | 10 | Topcon volumes. | [1](https://rocc.grand-challenge.org/) |
| [OCT Glaucoma Detection](../dataset-cards/r-914b235528a72b0b.md) | ophthalmology | partial | 11 | Glaucoma classification | [1](https://api.datacite.org/dois/10.5281/zenodo.1481223) |
| [OLIVES](../dataset-cards/r-1a587f2f9448b537.md) | ophthalmology | partial | 13 | Preprint reports 78189 slices over longitudinal visits from PRIME and TREX-DME. | [1](https://arxiv.org/pdf/2209.11195) [2](https://doi.org/10.52202/068431-0669) |
| [GAMMA](../dataset-cards/r-203f24cfb1bd0142.md) | ophthalmology | partial | 12 | Challenge scope only. 300 paired acquisitions from 276 patients across all modalities. Imported view may cover fewer samples. | [1](https://arxiv.org/pdf/2202.06511) [2](https://doi.org/10.1016/j.media.2023.102938) |
| [Farsiu Ophthalmology 2013](../dataset-cards/r-ceeeafd215193eac.md) | ophthalmology | partial | 11 | 35400 B-scans from 269 AMD and 115 control participants. | [1](https://people.duke.edu/~sf59/software.html) [2](https://doi.org/10.1016/j.ophtha.2013.07.013) |
| [Chiu IOVS 2011](../dataset-cards/r-aa3f79226c89f0e9.md) | ophthalmology | partial | 12 | Journal issue January 2012. | [1](https://people.duke.edu/~sf59/Chiu_IOVS_2011_dataset.htm) [2](https://people.duke.edu/~sf59/software.html) |
| [Chiu BOE 2014 dataset](../dataset-cards/r-de8ea20fb4fefd54.md) | ophthalmology | partial | 11 | Journal issue April 2015. | [1](https://people.duke.edu/~sf59/Chiu_BOE_2014_dataset.htm) [2](https://people.duke.edu/~sf59/software.html) |
| [Srinivasan BOE 2014](../dataset-cards/r-2ee21de58616f075.md) | ophthalmology | partial | 13 | 15 per group including controls. | [1](https://people.duke.edu/~sf59/Srinivasan_BOE_2014_dataset.htm) [2](https://people.duke.edu/~sf59/software.html) |
| [Soltanian Optica 2021](../dataset-cards/r-58d80aedb08ea5d0.md) | ophthalmology | partial | 12 | Academic research only. Citation required. | [1](https://people.duke.edu/~sf59/Soltanian_Optica_2021.htm) |
| [STAGE](../dataset-cards/r-9f2b358a5832f81d.md) | ophthalmology | partial | 12 | Challenge specification. | [1](https://api.datacite.org/dois/10.5281/zenodo.7835341) |
| [Eye OCT Datasets](../dataset-cards/r-0daf3337885015a9.md) | candidate | unresolved | 0 | Noor cohort has 148 volumes. Confirm Tianchi identity. | [1](https://www.nature.com/articles/s41598-025-19286-y) |
| [CATARACTS](../dataset-cards/r-5a98265b01a2128f.md) | ophthalmology | partial | 14 | Instrument presence detection | [1](https://cataracts.grand-challenge.org/Data/) [2](https://www.sciencedirect.com/science/article/pii/S136184151830865X) |
| [EndoVis 2020-CATARACTS Workflow](../dataset-cards/r-e401909192df8ead.md) | ophthalmology | partial | 6 | Workflow recognition | [1](https://opencas.dkfz.de/endovis/challenges/2020/) |
| [CatRelDet](../dataset-cards/r-73eeeb52b06d0555.md) | ophthalmology | partial | 13 | 18 training and 4 testing videos from Cataract-101. | [1](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) |
| [OphNet](../dataset-cards/r-ca1241b49306755d.md) | candidate | unresolved | 0 | Challenge edition differs from ECCV edition and distinguishes 1969 untrimmed videos from annotated subset. | [1](https://ophnet-challenge.github.io/) |
| [EndoVis20-CATARACTS](../dataset-cards/r-59559bfb7367ff79.md) | ophthalmology | partial | 10 | Semantic segmentation (4670 frames from 25 videos) | [1](https://arxiv.org/abs/2110.10965) |
| [Cataract-1K](../dataset-cards/r-c8fe2dbf9c09d0e4.md) | ophthalmology | partial | 10 | Collected 2021 to 2023. These are acquisition years. | [1](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md) |
| [LensID](../dataset-cards/r-20098c243d44406b.md) | ophthalmology | partial | 11 | Implantation phase detection (100 videos) · Lens segmentation (401 frames from 27 videos) · Pupil segmentation (189 frames from 16 videos) | [1](https://ftp.itec.aau.at/datasets/ovid/LensID/) |
| [CaDIS](../dataset-cards/r-32ded821e57921c5.md) | ophthalmology | partial | 12 | Extracted from CATARACTS training videos. | [1](https://arxiv.org/abs/2110.10965) [2](https://doi.org/10.1016/j.media.2021.102053) |
| [Cataract-101](../dataset-cards/r-ee17729748444c30.md) | ophthalmology | partial | 13 | Phase recognition | [1](https://api.datacite.org/dois/10.5281/zenodo.1220951) |
| [Ophora-160K](../dataset-cards/r-22ebe07fc5881a19.md) | ophthalmology | partial | 9 | Pair count is not a count of surgeries. | [1](https://arxiv.org/abs/2505.07449) |
