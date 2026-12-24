# Endoscopy verification audit

[Evolution](endoscopy_evolution.md) · [Field evidence](../data/exports/endoscopy_verified.jsonl) · [Changes](../data/exports/endoscopy_corrections.csv) · [Lineage](../data/exports/endoscopy_lineage.jsonl) · [Statistics](../analysis/endoscopy/statistics.json)

Screened 130 imported JSON rows representing 128 release records. README copies are excluded from the denominator. All Endoscopy and Video Datasets imports are included. A second pass screened names, links, modalities, anatomy and procedures across other categories. It includes capsule frames, preoperative inputs and negative controls. Ordinary external footage, colposcopy, microscopy and virtual CT colonography alone are outside scope. Mixed archives without stream-level documentation remain uncertain.

**89 partial reviews, 2 component-only records, 4 unresolved, 33 excluded, 0 fully verified.** A partial review establishes individual fields only. 89 records have 228 changed field comparisons including terminology normalization, missing values and exclusions. 32 releases have 79 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/endoscopy_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. An endoscopic stream can be flexible, capsule-based, laparoscopic, robotic or fetoscopic. Simulation and paired inputs are marked separately. A task view is a scoped objective, not a new cohort. Counts for patients, sessions, clips, frames, masks and questions are not interchangeable. A still export does not establish the length of a recording. Related views across upstream sections are retained. Challenge years, announcement years and paper dates are not used as proxies for deposit dates. For exclusions the imported description can establish scope without authenticating a release. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| Video Datasets | 75 |
| Endoscopy | 39 |
| 3D CT Datasets | 6 |
| Histopathology | 3 |
| Others | 3 |
| MRI Datasets | 1 |
| PET | 1 |
| 3D MR Datasets | 1 |
| 3D PET Datasets | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 35 |
| release_year | 3 |
| medical_specialty | 86 |
| anatomical_region | 65 |
| disease | 22 |
| imaging_modality | 89 |
| number_of_patients | 3 |
| number_of_images | 5 |
| number_of_volumes | 0 |
| number_of_frames | 10 |
| number_of_videos | 16 |
| input_structure | 89 |
| output_structure | 87 |
| annotation_type | 84 |
| annotation_granularity | 84 |
| original_tasks | 87 |
| original_data_source | 10 |
| subsequent_tasks | 6 |
| access_type | 23 |
| licence | 13 |
| dataset_name | 4 |
| representation | 2 |
| supervision | 4 |
| target_capabilities | 5 |
| sample_representation | 4 |
| number_of_qa_pairs | 1 |
| number_of_annotators | 4 |
| official_split | 12 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [DigestPath19](../dataset-cards/r-f0f241275a6ee0ec.md) | excluded | excluded | 0 | Pathology. No endoscopic stream identified in screening. | [1](https://digestpath2019.grand-challenge.org/Home/) |
| [Endo-Aid](../dataset-cards/r-2f602d93a5187f10.md) | excluded | excluded | 0 | Pathology. No endoscopic stream identified in screening. | [1](https://endo-aid.grand-challenge.org/) |
| [Hungarian-Colorectal-Screening](../dataset-cards/r-2f8a0007762a3123.md) | excluded | excluded | 0 | Pathology. No endoscopic stream identified in screening. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=91357370) [2](https://www.cancerimagingarchive.net/collection/hungarian-colorectal-screening/) [3](https://doi.org/10.1038/s41597-022-01450-y) |
| [Kavsir](../dataset-cards/r-c82c7fa161c9ba89.md) | endoscopy | partial | 11 | Landmarks, pathology and interventions. Edition unspecified. | [1](https://datasets.simula.no/kvasir/) [2](https://doi.org/10.1145/3083187.3083212) [3](https://www.nature.com/articles/s41597-020-00622-y) [4](https://datasets.simula.no/kvasir-seg/) |
| [EndoSlam](../dataset-cards/r-19c8d782618aa93f.md) | endoscopy | partial | 10 | Ex vivo and synthetic streams are separate. | [1](https://github.com/CapsuleEndoscope/EndoSLAM) [2](https://doi.org/10.1016/j.media.2021.102058) |
| [SARAS-MESAD](../dataset-cards/r-8ec9c7ff68f960c8.md) | endoscopy | partial | 10 | Real and phantom domains have 21 and 14 classes with 11 shared. | [1](https://saras-mesad.grand-challenge.org/dataset/) |
| [EAD19](../dataset-cards/r-44a5eb65131fc8d3.md) | endoscopy | partial | 8 | Artifact classes describe image quality. | [1](https://ead2019.grand-challenge.org/Data/) |
| [EndoCV2020-Sub Challenge1](../dataset-cards/r-28d3d9ed143d19c7.md) | endoscopy | partial | 8 | EAD track only. | [1](https://endocv.grand-challenge.org/) [2](https://doi.org/10.1016/j.media.2021.102002) [3](https://arxiv.org/abs/2010.06034) |
| [EndoVis15](../dataset-cards/r-51e520b784566061.md) | endoscopy | partial | 9 | Training component is not the challenge total. | [1](https://polyp.grand-challenge.org/) [2](https://polyp.grand-challenge.org/CVCClinicDB/) |
| [Surgical tool detection challenge (m2cai16-tool)](../dataset-cards/r-f48bf95b416d2c94.md) | endoscopy | partial | 10 | Laparoscopic cholecystectomy. | [1](https://camma.unistra.fr/datasets/) |
| [AIDA-E_1](../dataset-cards/r-b2126b24d93f3931.md) | endoscopy | partial | 10 | Small bowel mucosa. First training release scheduled for November 2015. | [1](https://aidasub-cleceliachy.grand-challenge.org/) |
| [AIDA-E_2](../dataset-cards/r-5a0f515b1a6a1aba.md) | endoscopy | partial | 10 | In vivo microscopy. First training release scheduled for November 2015. | [1](https://aidasub-clebarrett.grand-challenge.org/home/) |
| [AIDA-E_3](../dataset-cards/r-d6cc06fcec0d697b.md) | endoscopy | partial | 10 | Contrast-enhanced mucosal surface. First training release scheduled for November 2015. | [1](https://aidasub-chromogastro.grand-challenge.org/home/) |
| [CVC-ClinicDB](../dataset-cards/r-38946b06c489d601.md) | endoscopy | partial | 11 | Original CVC-ClinicDB. Mirror contents unconfirmed. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5549472/) |
| [Kvasir-SEG](../dataset-cards/r-4e45f0eab6a0c9ff.md) | endoscopy | partial | 13 | Manual delineations of Kvasir polyps. | [1](https://datasets.simula.no/kvasir-seg/) [2](https://doi.org/10.1007/978-3-030-37734-2_37) |
| [FetReg](../dataset-cards/r-0a44a51a2d3a2c9c.md) | endoscopy | partial | 11 | Registration required. No reference mosaic supplied. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) [2](https://www.sciencedirect.com/science/article/pii/S1361841523003262) |
| [SARAS-ESAD](../dataset-cards/r-1abf31a516a59413.md) | endoscopy | partial | 8 | Prostatectomy. Scheduled training release in 2020 only. Actual deposit date pending. | [1](https://saras-esad.grand-challenge.org) |
| [ImageCLEF 2016](../dataset-cards/r-1c11c51bb44eb5d8.md) | uncertain | unresolved | 0 | Mixed challenge. No isolated endoscopy cohort established. | [1](https://www.imageclef.org/2016/medical) |
| [ISBI-AIDA-CECI](../dataset-cards/r-9daca6413c6c1edc.md) | endoscopy | partial | 10 | Small bowel mucosa. First training release scheduled for November 2015. | [1](https://aidasub-cleceliachy.grand-challenge.org/) |
| [SUN-SEG](../dataset-cards/r-de0f6b61f88daa6c.md) | endoscopy | partial | 15 | Positive and negative frame counts partition one collection. Clip totals withheld. | [1](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) [2](https://github.com/GewelsJI/VPS) [3](https://doi.org/10.1007/s11633-022-1371-y) [4](https://arxiv.org/pdf/2306.16741) |
| [HyperKvasir](../dataset-cards/r-c9c5ceac9442f926.md) | endoscopy | partial | 16 | Still images and videos are separate media. | [1](https://www.nature.com/articles/s41597-020-00622-y) [2](https://doi.org/10.1038/s41597-020-00622-y) [3](https://arxiv.org/pdf/2306.16741) [4](https://github.com/simula/hyper-kvasir) |
| [Gastrointestinal Image ANAlysis (GIANA)](../dataset-cards/r-aeee670f784b73e2.md) | endoscopy | partial | 9 | Edition-specific tasks. No pooled total. | [1](https://giana.grand-challenge.org/) |
| [EndoVis 2015 - DAGI](../dataset-cards/r-55de7a9f3b643af8.md) | endoscopy | partial | 10 | Organizer describes approximately 800 images from 137 volunteers. Partition table retained separately. | [1](https://endovissub-abnormal.grand-challenge.org/Data/) |
| [EndoVis 2015 - EBCD](../dataset-cards/r-203e6cb087784f55.md) | endoscopy | partial | 10 | Validation set only. | [1](https://endovissub-barrett.grand-challenge.org/) |
| [EndoCV2020-Sub Challenge2](../dataset-cards/r-884e332c51734c29.md) | endoscopy | partial | 8 | EDD track only. Proposed organ list also mentions bladder. Generalization is struck out. Final organ breakdown withheld. | [1](https://edd2020.grand-challenge.org/) [2](https://doi.org/10.1016/j.media.2021.102002) [3](https://arxiv.org/abs/2010.06034) |
| [EndoVis 2015 - APDCV](../dataset-cards/r-b78022e807972b25.md) | endoscopy | partial | 9 | Training component is not the challenge total. | [1](https://polyp.grand-challenge.org/) |
| [EndoVis 2015 - IST_2D-Endoscopy](../dataset-cards/r-f58a63b2c9b304ed.md) | endoscopy | partial | 8 | Rigid and articulated instruments. Check view before comparing tracks. | [1](https://endovissub-instrument.grand-challenge.org/Data/) |
| [EndoVis 2018 - RSS](../dataset-cards/r-0ebe8ab897c8039a.md) | endoscopy | partial | 8 | Porcine nephrectomy. Left image annotated. Site reports 149 frames per training procedure. | [1](https://endovissub2018-roboticscenesegmentation.grand-challenge.org/Data/) |
| [ISBI-AIDA-EMIBS](../dataset-cards/r-bec6b82b47fd2e3b.md) | endoscopy | partial | 10 | In vivo microscopy. First training release scheduled for November 2015. | [1](https://aidasub-clebarrett.grand-challenge.org/home/) |
| [ISBI-AIDA-GCICS](../dataset-cards/r-7a59c432290a06ab.md) | endoscopy | partial | 10 | Contrast-enhanced mucosal surface. First training release scheduled for November 2015. | [1](https://aidasub-chromogastro.grand-challenge.org/home/) |
| [EndoVis2023-SIMS](../dataset-cards/r-0cf8f7bbf63c26e4.md) | endoscopy | partial | 7 | Four domains spanning robotic and laparoscopic imaging. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn47193563/wiki/621973) |
| [EndoVis2023-Syn-ISS](../dataset-cards/r-8a5c1a63a9d6a61d.md) | simulation or transfer | partial | 6 | Shaft, wrist and jaws. Two virtual sets with approximately 1200 and 1800 scenes. Approximate counts are not clinical cases. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn50908388/wiki/623004) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn50908388/wiki/623360) |
| [P2ILF](../dataset-cards/r-3b995cbc5f9f492f.md) | endoscopy | partial | 11 | Laparoscopic images paired with preoperative liver models. Paper year records first arXiv posting (2024). | [1](https://arxiv.org/abs/2401.15753) [2](https://p2ilf.grand-challenge.org/) |
| [EndoVis2023-SurgRIPE](../dataset-cards/r-77910a5618322d4a.md) | endoscopy | partial | 7 | RGB, masks and 3D models for two robotic tools. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51471789/wiki/622266) [2](https://www.sciencedirect.com/science/article/pii/S136184152500221X) |
| [m2caiSeg](../dataset-cards/r-dc158d30aaf502a0.md) | endoscopy | partial | 16 | Annotated frames counted once, separately from masks. Licence applies to Kaggle listing. Paper year records first arXiv posting (2020). | [1](https://arxiv.org/abs/2008.10134) [2](https://www.kaggle.com/api/v1/datasets/view/salmanmaq/m2caiseg) |
| [CVC-EndoSceneStill](../dataset-cards/r-1accd2aa40fe82c9.md) | uncertain | unresolved | 0 | Name suggests EndoSceneStill (912 images, 44 sequences, 36 patients). Link describes PICCOLO (3433 images, 40 patients). Neither count transferred. | [1](https://www.bioef.eus/es/actividad/necesitas-al-sistema-sanitario/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5549472/) |
| [Endo-FM](../dataset-cards/r-32e745cd136e030f.md) | endoscopy | partial | 8 | Aggregated pretraining streams. Clips are not procedures. Paper year records first arXiv posting (2023). | [1](https://arxiv.org/pdf/2306.16741) [2](https://arxiv.org/abs/2306.16741) |
| [SegSTRONG-C](../dataset-cards/r-f32e885f79fab35e.md) | endoscopy | partial | 9 | Paired clean and corrupted replays. Imported project link does not establish release identity. Paper year records first arXiv posting (2024). | [1](https://arxiv.org/abs/2407.11906) [2](https://github.com/hding2455/CaRTS) |
| [SegCol](../dataset-cards/r-4764542acb7dbc64.md) | endoscopy | partial | 11 | Consecutive batches of 40 from EndoMapper. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628023) |
| [FedSurg](../dataset-cards/r-c77505163c998b4c.md) | endoscopy | partial | 8 | Four centers. Each video contributes 200 frames around keyframe 100. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn53137385/wiki/626696) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn53137385/wiki/626516) |
| [ColonINST](../dataset-cards/r-c34a1b63e1e7e42d.md) | endoscopy | partial | 8 | ColonINST versions require separate denominators. | [1](https://arxiv.org/abs/2410.17241) [2](https://doi.org/10.1007/s11633-025-1597-6) [3](https://huggingface.co/ai4colonoscopy/ColonGPT-stg1) |
| [ColonVQA](../dataset-cards/r-4131746ec0011d7b.md) | endoscopy | partial | 12 | 76 findings across 18 tasks. Questions can reuse images. Paper year records first arXiv posting (2025). | [1](https://arxiv.org/pdf/2512.03667) [2](https://arxiv.org/abs/2512.03667) |
| [Intel & MobileODT Cervical Cancer Screening](../dataset-cards/r-4bc3c616831c19d7.md) | excluded | excluded | 0 | Colposcopy outside luminal and operative scope. No endoscopic stream identified in screening. |  |
| [KvasirCapsule-SEG](../dataset-cards/r-8a2a67e267d55339.md) | endoscopy | partial | 14 | Capsule frames, imported under colposcopy. | [1](https://github.com/DebeshJha/Kvasircapsule-SEG) [2](https://www.kaggle.com/api/v1/datasets/view/debeshjha1/kvasircapsuleseg) |
| [UniMedVL-5M](../dataset-cards/r-a349f0f6b3ad42a4.md) | uncertain | unresolved | 0 | Mixed vision-language collection. Endoscopic subset not established. |  |
| [SegTHOR](../dataset-cards/r-60105cd9528d2c64.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://competitions.codalab.org/competitions/21145) |
| [CT COLONOGRAPHY](../dataset-cards/r-b2294bee1df89c43.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://www.cancerimagingarchive.net/collection/ct-colonography/) |
| [TCGA-ESCA](../dataset-cards/r-1d9e2bb51ece5688.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://www.cancerimagingarchive.net/collection/tcga-esca/) |
| [CMB-GEC](../dataset-cards/r-79901dc929ab8554.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [EndoVis 2022 - P2ILF 3D-CT](../dataset-cards/r-07804dc01f2f694a.md) | linked or simulated | component_only | 0 | Preoperative 3D input paired with laparoscopic views. CT is not a laparoscopic frame. | [1](https://arxiv.org/abs/2401.15753) |
| [APOLLO-5-ESCA](../dataset-cards/r-5ce83a3acc2cb9ff.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://wiki.cancerimagingarchive.net/login.action?os_destination=%2Fpages%2Fviewpage.action%3FpageId%3D96338104&permissionViolation=true) |
| [UW-Madison GI Tract Image Segmentation](../dataset-cards/r-b76b789ee029b02b.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. | [1](https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation) |
| [CMB-GEC](../dataset-cards/r-52092998783fa4c8.md) | excluded | excluded | 0 | Radiology including virtual views. No endoscopic stream identified in screening. |  |
| [CholecT50](../dataset-cards/r-cec623fed2d14156.md) | endoscopy | partial | 18 | 45 Cholec80 videos and five from Cholec120. | [1](https://github.com/CAMMA-public/cholect50) [2](https://cholectriplet2022.grand-challenge.org/) [3](https://github.com/cai4cai/cholec_instance_seg) [4](https://github.com/CAMMA-public/camma_dataset_overlaps) [5](https://github.com/CAMMA-public/cholect50/blob/master/README.md?plain=1) |
| [CholecTriplet 2021](../dataset-cards/r-144e662f40a21850.md) | endoscopy | partial | 8 | CholecT45 excludes challenge test cases. Its deposit date does not date the challenge. | [1](https://cholectriplet2021.grand-challenge.org/) |
| [SurgVisDom](../dataset-cards/r-84c28cc47fc6a791.md) | simulation or transfer | partial | 7 | Porcine and simulated surgery. | [1](https://surgvisdom.grand-challenge.org/) |
| [CATARACTS](../dataset-cards/r-5a98265b01a2128f.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://cataracts.grand-challenge.org/) [2](https://cataracts.grand-challenge.org/Data/) [3](https://arxiv.org/abs/2110.10965) |
| [EndoVis 2018-SWAS](../dataset-cards/r-43d123c191533689.md) | endoscopy | partial | 7 | Colorectal surgery. | [1](https://endovissub2017-workflow.grand-challenge.org/) |
| [EndoVis 2019-SWSA](../dataset-cards/r-7d8fc51f4ad2fb2d.md) | endoscopy | partial | 8 | Cholecystectomy. | [1](https://endovissub-workflowandskill.grand-challenge.org/EndoVisSub-WorkflowAndSkill/) |
| [EndoVis 2020-CATARACTS Workflow](../dataset-cards/r-e401909192df8ead.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://cataracts2020.grand-challenge.org/) [2](https://opencas.dkfz.de/endovis/challenges/2020/) |
| [EndoVis 2020-MISAW](../dataset-cards/r-fab630055dd22b08.md) | excluded | excluded | 0 | Microscope simulation. No endoscopic stream identified in screening. | [1](https://www.synapse.org/Synapse:syn21776936/wiki/601700) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn21776936/wiki/601701) |
| [EndoVis 2021-PETRAW](../dataset-cards/r-05d9681cebe974e5.md) | linked or simulated | component_only | 0 | Virtual peg transfer with video, kinematics and masks. No clinical procedures counted. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25147789/wiki/608879) |
| [EndoVis 2022-SurgToolLoc](../dataset-cards/r-7ab282bdbf1f6402.md) | endoscopy | partial | 9 | Training clips shared across editions. Test data differ. | [1](https://surgtoolloc23.grand-challenge.org/data-description/) |
| [T3 Challenge](../dataset-cards/r-6874e7f1cd35f866.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://thompson-challenge.grand-challenge.org/) |
| [Endo-FM](../dataset-cards/r-18f039843f8e5b26.md) | endoscopy | partial | 8 | Aggregated pretraining streams. Clips are not procedures. Paper year records first arXiv posting (2023). | [1](https://arxiv.org/pdf/2306.16741) [2](https://arxiv.org/abs/2306.16741) |
| [OSS](../dataset-cards/r-a234acfe4b2aa7f9.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://www.synapse.org/Synapse:syn54123724/wiki/626561) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54123724/wiki/626578) |
| [FedSurg](../dataset-cards/r-33820d1a37de8b62.md) | endoscopy | partial | 8 | Four centers. Each video contributes 200 frames around keyframe 100. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn53137385/wiki/626696) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn53137385/wiki/626516) |
| [CardiacUDC](../dataset-cards/r-46a56d60e885b7f7.md) | excluded | excluded | 0 | Ultrasound. No endoscopic stream identified in screening. | [1](https://www.kaggle.com/datasets/xiaoweixumedicalai/cardiacudc-dataset) [2](https://ultrasound-open-access.nidusai.ca/) |
| [m2cai16-tool](../dataset-cards/r-9b0c18e520fc7586.md) | endoscopy | partial | 11 | Laparoscopic cholecystectomy. | [1](https://camma.unistra.fr/datasets/) [2](https://ai.stanford.edu/~syyeung/tooldetection.html) |
| [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) | endoscopy | partial | 14 | 13 surgeons. Different annotation rates. | [1](https://camma.unistra.fr/datasets/) [2](https://doi.org/10.1109/tmi.2016.2593957) [3](https://github.com/cai4cai/cholec_instance_seg) [4](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| [SAGES-CVS](../dataset-cards/r-1dfac672d77b1fda.md) | endoscopy | partial | 10 | Three criteria and 18 frames per case. | [1](https://www.cvschallenge.org/the-challenge-2) |
| [CatRelDet](../dataset-cards/r-73eeeb52b06d0555.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) |
| [SurgicalActions160](../dataset-cards/r-fbd94132e0086364.md) | endoscopy | partial | 10 | 16 gynecological action categories with ten clips each. | [1](https://ftp.itec.aau.at/datasets/SurgicalActions160/) [2](https://doi.org/10.1007/s11042-017-5252-2) |
| [OphNet](../dataset-cards/r-ca1241b49306755d.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://minghu0830.github.io/OphNet-benchmark/) |
| [NurVid](../dataset-cards/r-41fa4892a75ca84d.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://github.com/minghu0830/NurViD-benchmark) [2](https://arxiv.org/abs/2310.13347) |
| [m2cai16-workflow](../dataset-cards/r-a9ee1166ebe0125e.md) | endoscopy | partial | 10 | Some procedures also appear in Cholec80. | [1](https://camma.unistra.fr/datasets/) |
| [EndoCV 2021](../dataset-cards/r-fcd3d58e2b5993d8.md) | endoscopy | partial | 12 | Cross-center evaluation. Training release announced February 5, 2021. | [1](https://endocv2021.grand-challenge.org/) [2](https://doi.org/10.1038/s41598-024-52063-x) [3](https://www.nature.com/articles/s41597-023-01981-y) |
| [AdaptOR2021](../dataset-cards/r-54a80da4e79224eb.md) | endoscopy | partial | 8 | Mitral valve repair. Simulation and intraoperative samples kept separate. | [1](https://adaptor2021.github.io/datasetinfo/) |
| [CholecTriplet2022](../dataset-cards/r-66dc631c6da0520e.md) | endoscopy | partial | 8 | CholecT50 challenge view. | [1](https://cholectriplet2022.grand-challenge.org/) |
| [m2cai16-tool-locations](../dataset-cards/r-df123fcd0c52257a.md) | endoscopy | partial | 10 | Seven categories. First ten source videos. | [1](https://ai.stanford.edu/~syyeung/tooldetection.html) |
| [A-AFMA](../dataset-cards/r-9c7eee18898d4104.md) | excluded | excluded | 0 | Ultrasound. No endoscopic stream identified in screening. | [1](https://a-afma.grand-challenge.org/) |
| [GIANA](../dataset-cards/r-23779951aa9c8b86.md) | endoscopy | partial | 9 | Edition-specific tasks. No pooled total. | [1](https://giana.grand-challenge.org/) |
| [EndoVis 2021-SimSurgSkill](../dataset-cards/r-53b36d9eaf365dcc.md) | uncertain | unresolved | 0 | Virtual skills evaluated with simulator metrics such as needle drops. Endoscope view unconfirmed. | [1](https://www.synapse.org/Synapse:syn25127311/wiki/608840) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25127311/wiki) |
| [AVOS](../dataset-cards/r-c081e2a3a9fe42f1.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://research.bidmc.org/surgical-informatics/avos) |
| [EndoVis 2022-SimCol-to-3D](../dataset-cards/r-4cbbc19a4c7732e4.md) | endoscopy | partial | 10 | Synthetic depth and synthetic or real camera motion. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn28548633/wiki/617244) [2](https://github.com/anitarau/simcol) [3](https://arxiv.org/abs/2307.11261) |
| [KBD](../dataset-cards/r-250067903134ed08.md) | endoscopy | partial | 8 | Laparoscopic kidney images. | [1](https://endovissub2017-kidneyboundarydetection.grand-challenge.org/) |
| [EndoVis15-IST](../dataset-cards/r-b64bfc62ce570801.md) | endoscopy | partial | 8 | Rigid and articulated instruments. Check view before comparing tracks. | [1](https://endovissub-instrument.grand-challenge.org/Data/) |
| [Robotic Instrument Segmentation](../dataset-cards/r-678bdd66c4ac0314.md) | endoscopy | partial | 9 | Ten porcine robotic sequences. Paper year records first arXiv posting (2019). | [1](https://discovery.ucl.ac.uk/id/eprint/10069480/1/1902.06426v2.pdf) [2](https://arxiv.org/abs/1902.06426) |
| [ROBUST-MIS](../dataset-cards/r-7b9e63e09d0ea6d6.md) | endoscopy | partial | 9 | Approximately ten thousand frames across 30 procedures. The target is the last frame. Detection uses instance IDs. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn18779624/wiki) [2](https://doi.org/10.1016/j.media.2020.101920) |
| [EndoVis20-CATARACTS](../dataset-cards/r-59559bfb7367ff79.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://arxiv.org/abs/2110.10965) |
| [EndoVis21-HeiSurf](../dataset-cards/r-02f32946ef738031.md) | endoscopy | partial | 10 | HeiSurF annotations cover selected images. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092953/) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25101790/wiki) |
| [EndoVis22-P2ILF](../dataset-cards/r-c467c9a9ec48af07.md) | endoscopy | partial | 11 | Laparoscopic images paired with preoperative liver models. Paper year records first arXiv posting (2024). | [1](https://arxiv.org/abs/2401.15753) |
| [SegSTRONG-C](../dataset-cards/r-b6d5d530792ee68f.md) | endoscopy | partial | 9 | Paired clean and corrupted replays. Imported project link does not establish release identity. Paper year records first arXiv posting (2024). | [1](https://arxiv.org/abs/2407.11906) |
| [SegCol](../dataset-cards/r-572ec375676f0fed.md) | endoscopy | partial | 11 | Consecutive batches of 40 from EndoMapper. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) |
| [FetReg](../dataset-cards/r-3a102baf717a2fd9.md) | endoscopy | partial | 11 | Registration required. No reference mosaic supplied. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) [2](https://www.sciencedirect.com/science/article/pii/S1361841523003262) |
| [EndoVis23-PitVis](../dataset-cards/r-d335075043b2e87f.md) | endoscopy | partial | 17 | Transsphenoidal pituitary surgery. Dataset card ties release to MICCAI 2024 despite PitVis-2023 naming. Paper year records first arXiv posting (2024). | [1](https://huggingface.co/datasets/drdreets/PitVis-2023) [2](https://arxiv.org/abs/2409.01184) |
| [EndoVis23-SurgToolLoc](../dataset-cards/r-14f048f697840995.md) | endoscopy | partial | 9 | Training clips shared across editions. Test data differ. | [1](https://surgtoolloc23.grand-challenge.org/data-description/) [2](https://surgvu24.grand-challenge.org/data-description/) |
| [EndoVis18-RSS](../dataset-cards/r-6ee2093879bd48a7.md) | endoscopy | partial | 8 | Porcine nephrectomy. Left image annotated. Site reports 149 frames per training procedure. | [1](https://endovissub2018-roboticscenesegmentation.grand-challenge.org/Data/) |
| [EndoVis22-SAR-RARP50](../dataset-cards/r-0cfd380788183e92.md) | endoscopy | partial | 10 | 50 suturing segments from robot-assisted prostatectomy. Paper year records first arXiv posting (2023). | [1](https://arxiv.org/abs/2401.00496) |
| [PhaKIR](../dataset-cards/r-7198f7b10296369b.md) | endoscopy | partial | 10 | Human cholecystectomy. Scheduled training release in 2024 only. Actual deposit date pending. | [1](https://phakir.re-mic.de/images/PhaKIR_Data_Description_and_Labeling_Instructions_v2.pdf) [2](https://phakir.re-mic.de/) |
| [SurgVU](../dataset-cards/r-7c090ba3d1b185fb.md) | endoscopy | partial | 7 | Training sessions can span multiple video files. | [1](https://surgvu24.grand-challenge.org/data-description/) |
| [Cataract-1K](../dataset-cards/r-c8fe2dbf9c09d0e4.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://github.com/Negin-Ghamsarian/Cataract-1K) [2](https://github.com/Negin-Ghamsarian/Cataract-1K/blob/main/README.md) |
| [LensID](../dataset-cards/r-20098c243d44406b.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://ftp.itec.aau.at/datasets/ovid/LensID/) |
| [AutoLaparo](../dataset-cards/r-d950c1330bc2bce4.md) | endoscopy | partial | 12 | Academic use. Clips nest within hysterectomy procedures. | [1](https://autolaparo.github.io/) |
| [CholecSeg8k](../dataset-cards/r-63b8064da6b410a6.md) | endoscopy | partial | 16 | 17 clips sampled from Cholec80. Paper year records first arXiv posting (2020). | [1](https://arxiv.org/abs/2012.12453) [2](https://github.com/cai4cai/cholec_instance_seg) |
| [CholecInstanceSeg](../dataset-cards/r-137eb5483194e203.md) | endoscopy | partial | 12 | Approximately 41.9k frames and 64.4k tools across 85 procedures. | [1](https://github.com/cai4cai/cholec_instance_seg) [2](https://doi.org/10.1038/s41597-025-05163-w) |
| [CaDIS](../dataset-cards/r-32ded821e57921c5.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://cataracts.grand-challenge.org/CaDIS/) [2](https://arxiv.org/abs/2110.10965) [3](https://doi.org/10.1016/j.media.2021.102053) |
| [Endoscapes2023](../dataset-cards/r-736bae8333ef7e3a.md) | endoscopy | partial | 14 | Subsets share procedures. | [1](https://github.com/CAMMA-public/Endoscapes) [2](https://doi.org/10.1109/tmi.2023.3333034) [3](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| [The Dresden Surgical Anatomy Dataset](../dataset-cards/r-bddbd412e873a13a.md) | endoscopy | partial | 11 | Script deposit is distinct from image archive. | [1](https://www.nature.com/articles/s41597-022-01719-2) [2](https://doi.org/10.1038/s41597-022-01719-2) [3](https://api.datacite.org/dois/10.5281/zenodo.6958337) |
| [PolypGen](../dataset-cards/r-e2d7295e6e231635.md) | endoscopy | partial | 13 | Single images and sequence frames. Redistribution prohibited by the source. | [1](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn26376615/wiki) [2](https://doi.org/10.1038/s41597-023-01981-y) |
| [ASU-Mayo polyp database](../dataset-cards/r-5079ffd5a2805a8c.md) | endoscopy | partial | 9 | ASU-Mayo challenge component. | [1](https://knowledge.lancashire.ac.uk/id/eprint/17023/2/17023%20Final%20Version.pdf) |
| [GynSurg](../dataset-cards/r-a8878d24dd6044b9.md) | endoscopy | partial | 7 | Gynecological procedures. Subsets overlap. Licence paragraph names ENID. Applicability to GynSurg remains uncertain. | [1](https://ftp.itec.aau.at/datasets/GynSurge/) |
| [SurgT: Surgical Track](../dataset-cards/r-b1d2cad9c195f844.md) | endoscopy | partial | 10 | Stereo views share cases. Paper year records first arXiv posting (2023). | [1](https://arxiv.org/abs/2302.03022) |
| [STIR](../dataset-cards/r-f910fae330546b17.md) | endoscopy | partial | 9 | Over 3000 infrared labels. Paper year records first arXiv posting (2023). | [1](https://arxiv.org/abs/2309.16782) |
| [HiSWA-RLLS](../dataset-cards/r-5cbca508a6fb72dc.md) | endoscopy | partial | 10 | Four steps, 12 tasks and 34 activities. | [1](https://opencas.dkfz.de/endovis/wp-content/uploads/2024/05/39-Endoscopic-Vision-Challenge-2024.pdf) [2](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54626087/wiki) |
| [Egosurgery](../dataset-cards/r-bdf88b11747b28b7.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://github.com/Fujiry0/EgoSurgery) |
| [TN-SCUI2020](../dataset-cards/r-3d2cc121f072a6c4.md) | excluded | excluded | 0 | Ultrasound. No endoscopic stream identified in screening. | [1](https://tn-scui2020.grand-challenge.org/) |
| [EchoNet-Dynamic](../dataset-cards/r-e6ce6acff7c361d4.md) | excluded | excluded | 0 | Ultrasound. No endoscopic stream identified in screening. | [1](https://echonet.github.io/dynamic/index.html) |
| [Gastrointestinal Atlas](../dataset-cards/r-977305d930862bc3.md) | endoscopy | partial | 4 | Educational atlas with over 5000 videos. No benchmark inferred. | [1](http://www.gastrointestinalatlas.com/english/english.html) |
| [Cataract-101](../dataset-cards/r-ee17729748444c30.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://api.datacite.org/dois/10.5281/zenodo.1220951) [2](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) |
| [MedVidQA](../dataset-cards/r-17c5597bda0055a3.md) | excluded | excluded | 0 | External, open or instructional video. No endoscopic stream identified in screening. | [1](https://opendatalab.org.cn/MedVidQA/download) |
| [HMC-QU](../dataset-cards/r-54b4a5349873b5a9.md) | excluded | excluded | 0 | Ultrasound. No endoscopic stream identified in screening. | [1](https://aistudio.baidu.com/datasetdetail/102406) |
| [Endovis 2019-SCRE](../dataset-cards/r-7e0d0a9b8e815f68.md) | endoscopy | partial | 7 | Stereo reconstruction. | [1](https://endovissub2019-scared.grand-challenge.org/) |
| [HyperKvasir](../dataset-cards/r-99f7fa16c868f353.md) | endoscopy | partial | 8 | Video view of HyperKvasir. Do not add to parent. | [1](https://www.nature.com/articles/s41597-020-00622-y) [2](https://github.com/simula/hyper-kvasir) |
| [ERS](../dataset-cards/r-c571b0bedd3b87ea.md) | endoscopy | partial | 13 | Approximately 3600 precise and 22600 approximate masks in flexible and capsule video. Approximate neighboring labels differ from precise annotations. | [1](https://cvlab.eti.pg.gda.pl/en/publications/endoscopy-dataset) |
| [SUN-SEG](../dataset-cards/r-e6337a77b6c1d7f0.md) | endoscopy | partial | 14 | Positive and negative frame counts partition one collection. Clip totals withheld. | [1](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) [2](https://github.com/GewelsJI/VPS) [3](https://doi.org/10.1007/s11633-022-1371-y) |
| [SARAS-MESAD](../dataset-cards/r-08b22fef45512b15.md) | endoscopy | partial | 10 | Real and phantom domains have 21 and 14 classes with 11 shared. | [1](https://saras-mesad.grand-challenge.org/dataset/) |
| [Ophora-160K](../dataset-cards/r-22ebe07fc5881a19.md) | excluded | excluded | 0 | Ophthalmic imaging or surgery. No endoscopic stream identified in screening. | [1](https://github.com/uni-medical/Ophora) [2](https://arxiv.org/abs/2505.07449) |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [Kavsir](https://www.nature.com/articles/s41597-020-00622-y) | v1 | images | 4000 |
| [Kavsir](https://www.nature.com/articles/s41597-020-00622-y) | v2 | images | 8000 |
| [EndoSlam](https://github.com/CapsuleEndoscope/EndoSLAM) | Ex vivo | frames | 42700 |
| [EndoSlam](https://github.com/CapsuleEndoscope/EndoSLAM) | Synthetic | frames | 21887 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Training real | frames | 23366 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Training phantom | frames | 22609 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Validation real | frames | 2024 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Validation phantom | frames | 2285 |
| [CVC-ClinicDB](https://pmc.ncbi.nlm.nih.gov/articles/PMC5549472/) | Source videos | sequences | 31 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Segmentation | images | 2060 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Segmentation | procedures | 18 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Mosaicking | images | 7411 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Mosaicking | clips | 18 |
| [SUN-SEG](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) | Positive | frames | 49136 |
| [SUN-SEG](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) | Negative | frames | 109554 |
| [HyperKvasir](https://www.nature.com/articles/s41597-020-00622-y) | Labeled | images | 10662 |
| [HyperKvasir](https://www.nature.com/articles/s41597-020-00622-y) | Unlabeled | images | 99417 |
| [EndoVis 2015 - DAGI](https://endovissub-abnormal.grand-challenge.org/Data/) | Training abnormal | images | 260 |
| [EndoVis 2015 - DAGI](https://endovissub-abnormal.grand-challenge.org/Data/) | Training normal | images | 205 |
| [EndoVis 2015 - DAGI](https://endovissub-abnormal.grand-challenge.org/Data/) | Test abnormal | images | 129 |
| [EndoVis 2015 - DAGI](https://endovissub-abnormal.grand-challenge.org/Data/) | Test normal | images | 104 |
| [EndoVis 2015 - EBCD](https://endovissub-barrett.grand-challenge.org/) | Validation | images | 100 |
| [EndoVis 2018 - RSS](https://endovissub2018-roboticscenesegmentation.grand-challenge.org/Data/) | Training | procedures | 16 |
| [P2ILF](https://arxiv.org/abs/2401.15753) | Training | images | 167 |
| [P2ILF](https://arxiv.org/abs/2401.15753) | Training | patients | 9 |
| [P2ILF](https://arxiv.org/abs/2401.15753) | Evaluation | images | 16 |
| [P2ILF](https://arxiv.org/abs/2401.15753) | Evaluation | patients | 2 |
| [Endo-FM](https://arxiv.org/pdf/2306.16741) | Pretraining | clips | 32896 |
| [SegCol](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) | Training | frames | 2000 |
| [SegCol](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) | Validation | frames | 560 |
| [EndoVis 2022-SurgToolLoc](https://surgtoolloc23.grand-challenge.org/data-description/) | Shared 30-second training set | clips | 24695 |
| [Endo-FM](https://arxiv.org/pdf/2306.16741) | Pretraining | clips | 32896 |
| [SurgicalActions160](https://ftp.itec.aau.at/datasets/SurgicalActions160/) | Action classification | clips | 160 |
| [AdaptOR2021](https://adaptor2021.github.io/datasetinfo/) | Training simulation | frames | 2708 |
| [AdaptOR2021](https://adaptor2021.github.io/datasetinfo/) | Training simulation | landmarks | 33872 |
| [AdaptOR2021](https://adaptor2021.github.io/datasetinfo/) | Training intraoperative | frames | 2376 |
| [AdaptOR2021](https://adaptor2021.github.io/datasetinfo/) | Training intraoperative | landmarks | 23938 |
| [AdaptOR2021](https://adaptor2021.github.io/datasetinfo/) | Training intraoperative | patients | 4 |
| [m2cai16-tool-locations](https://ai.stanford.edu/~syyeung/tooldetection.html) | Tool detection | boxes | 3141 |
| [ROBUST-MIS](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn18779624/wiki) | Source recordings | procedures | 30 |
| [EndoVis22-P2ILF](https://arxiv.org/abs/2401.15753) | Training | images | 167 |
| [EndoVis22-P2ILF](https://arxiv.org/abs/2401.15753) | Training | patients | 9 |
| [EndoVis22-P2ILF](https://arxiv.org/abs/2401.15753) | Evaluation | images | 16 |
| [EndoVis22-P2ILF](https://arxiv.org/abs/2401.15753) | Evaluation | patients | 2 |
| [SegCol](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) | Training | frames | 2000 |
| [SegCol](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn54124209/wiki/628031) | Validation | frames | 560 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Segmentation | images | 2060 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Segmentation | procedures | 18 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Mosaicking | images | 7411 |
| [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) | Mosaicking | clips | 18 |
| [EndoVis23-SurgToolLoc](https://surgtoolloc23.grand-challenge.org/data-description/) | Shared 30-second training set | clips | 24695 |
| [EndoVis18-RSS](https://endovissub2018-roboticscenesegmentation.grand-challenge.org/Data/) | Training | procedures | 16 |
| [EndoVis22-SAR-RARP50](https://arxiv.org/abs/2401.00496) | Suturing | segments | 50 |
| [SurgVU](https://surgvu24.grand-challenge.org/data-description/) | Training | videos | 280 |
| [SurgVU](https://surgvu24.grand-challenge.org/data-description/) | Training | sessions | 155 |
| [AutoLaparo](https://autolaparo.github.io/) | Motion prediction | clips | 300 |
| [Endoscapes2023](https://github.com/CAMMA-public/Endoscapes) | CVS201 | frames | 11090 |
| [Endoscapes2023](https://github.com/CAMMA-public/Endoscapes) | BBox201 | frames | 1933 |
| [Endoscapes2023](https://github.com/CAMMA-public/Endoscapes) | Public Seg50 within BBox201 | frames | 493 |
| [Endoscapes2023](https://github.com/CAMMA-public/Endoscapes) | Private Seg201 within BBox201 | frames | 1933 |
| [GynSurg](https://ftp.itec.aau.at/datasets/GynSurge/) | Gynecologic actions | videos | 152 |
| [GynSurg](https://ftp.itec.aau.at/datasets/GynSurge/) | Instrument segmentation | frames | 11352 |
| [GynSurg](https://ftp.itec.aau.at/datasets/GynSurge/) | Anatomy segmentation | frames | 1010 |
| [SurgT: Surgical Track](https://arxiv.org/abs/2302.03022) | Clinical | cases | 20 |
| [SUN-SEG](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) | Positive | frames | 49136 |
| [SUN-SEG](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) | Negative | frames | 109554 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Training real | frames | 23366 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Training phantom | frames | 22609 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Validation real | frames | 2024 |
| [SARAS-MESAD](https://saras-mesad.grand-challenge.org/dataset/) | Validation phantom | frames | 2285 |
