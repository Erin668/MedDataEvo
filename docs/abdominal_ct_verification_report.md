# Abdominal CT verification audit

[Evolution](abdominal_ct_evolution.md) · [Field evidence](../data/exports/abdominal_ct_verified.jsonl) · [Changes](../data/exports/abdominal_ct_corrections.csv) · [Lineage](../data/exports/abdominal_ct_lineage.jsonl) · [Statistics](../analysis/abdominal_ct/statistics.json)

Screened 427 imported JSON rows representing 407 release records. README copies are excluded from the denominator. All CT categories and anatomy or family matches across other sections were screened. Non-abdominal controls and uncertain archive views remain in the register.

**28 partial reviews, 43 component-only records, 68 unresolved, 267 excluded, 1 fully verified.** A partial review establishes individual fields only. 29 records have 55 changed field comparisons including terminology normalization, missing values and exclusions. 4 releases have 8 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/abdominal_ct_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. Counts refer to the indicated edition. Volumes, cases, patients, label files and task views cannot be pooled. Component evidence applies only to the named subset. Paper years may denote preprints. Access terms for parent images require separate review. Unresolved imports are leads only.Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| 3D CT Datasets | 261 |
| CT Datasets | 36 |
| Video Datasets | 27 |
| Histopathology | 24 |
| Endoscopy | 17 |
| 3D PET Datasets | 14 |
| 3D MR Datasets | 11 |
| 3D Ultrasound Datasets | 8 |
| Ultrasound | 7 |
| MRI Datasets | 7 |
| PET | 6 |
| X-ray Datasets | 4 |
| 3D Other Datasets | 2 |
| Dermoscopy | 1 |
| Fundus Photography | 1 |
| Microscopy | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 10 |
| release_year | 5 |
| medical_specialty | 29 |
| anatomical_region | 29 |
| disease | 6 |
| imaging_modality | 29 |
| number_of_patients | 3 |
| number_of_images | 0 |
| number_of_volumes | 12 |
| number_of_frames | 0 |
| number_of_videos | 0 |
| input_structure | 29 |
| output_structure | 29 |
| annotation_type | 29 |
| annotation_granularity | 29 |
| original_tasks | 29 |
| original_data_source | 0 |
| subsequent_tasks | 0 |
| access_type | 7 |
| licence | 8 |
| dataset_name | 14 |
| representation | 15 |
| supervision | 16 |
| target_capabilities | 16 |
| sample_representation | 5 |
| number_of_qa_pairs | 0 |
| number_of_annotators | 0 |
| official_split | 0 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [LoDoPaB-CT](../dataset-cards/r-99cdef724c252d70.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [5K+ CT Images on Fractured Limbs](../dataset-cards/r-bd48fc063ed5acdd.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AREN0534](../dataset-cards/r-d20aaa8a77c846fb.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CT Medical Images](../dataset-cards/r-f34efaccf2c980c2.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [National Lung Screening Trial](../dataset-cards/r-afa77b7c4bf75464.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RSNA Intracranial Hemorrhage Detection](../dataset-cards/r-db1ba9faf4d3cd1e.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CT diagnosis of COVID-19](../dataset-cards/r-e0333e0869de0ca5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID-19-CT SCAN IMAGES](../dataset-cards/r-7faef6782fbf8ea3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID_CT_COVID-CT](../dataset-cards/r-b9034c7a90151142.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Chest CT-Scan images Dataset](../dataset-cards/r-87c483768385699a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Cranium Image Dataset](../dataset-cards/r-7581588e800ea91c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [SARS-COV-2 Ct-Scan Dataset](../dataset-cards/r-386fcc33e6d39bf3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [The Visible Human Project](../dataset-cards/r-2c9f7a9b14af0301.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RadImageNet (Subset: CT)](../dataset-cards/r-abe4a01d37dc2021.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Brain CT Images with ICH Masks](../dataset-cards/r-785d5b32e224b3bf.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-CRC](../dataset-cards/r-4bd021462dd58f28.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CMB-GEC](../dataset-cards/r-af79519cc860fb3b.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-MML](../dataset-cards/r-b4a7eed192755573.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CMB-PCA](../dataset-cards/r-e3d4ba085a4bda58.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CPTAC-LSCC_CT_PET](../dataset-cards/r-fcf818872593857b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Finding and Measuring Lungs in CT Data](../dataset-cards/r-dabdc1ebc081c34c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Head CT Image Data](../dataset-cards/r-36e4464d1f6e9445.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [LDCTIQAC2023](../dataset-cards/r-0a76dcf008e2a501.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [APOLLO-5](../dataset-cards/r-730708513544dd78.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-057c487810ce7aec.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-LCA](../dataset-cards/r-15aa74b94a2a0db9.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [RIDER Phantom PET-CT](../dataset-cards/r-0c81dabfb1e4b733.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AHOD0831](../dataset-cards/r-a8a4010dc5e48328.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Prostate-MRI](../dataset-cards/r-195938c1d3c3e000.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AREN0532](../dataset-cards/r-349e13f8c8cdc005.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ImageCLEF 2016 (Duplicate)](../dataset-cards/r-ee13fa1cbc9fd28d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QUBIQ2020](../dataset-cards/r-67919da98c8e0cde.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [QUBIQ2021_2D_CT](../dataset-cards/r-ce7d1f57ab105fbf.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CMB-CRC](../dataset-cards/r-163b5e01970b507f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PENGWIN2024-Task2](../dataset-cards/r-b65b28d0056daddc.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AREN0534](../dataset-cards/r-2615d0a3415fedf1.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CMB-CRC](../dataset-cards/r-198c5fda736ec9e0.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Prostate Fused-MRI-Pathology](../dataset-cards/r-8d4db1d2ec8698dc.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [RadImageNet (Subset: MR)](../dataset-cards/r-a01c1f8b7cc339c0.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [QUBIQ2020](../dataset-cards/r-ed109dbb871d2ebb.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [QUBIQ2021_2D_MR](../dataset-cards/r-ccce6d0387bfca90.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [DigestPath19](../dataset-cards/r-f0f241275a6ee0ec.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ANHIR](../dataset-cards/r-d5e01803e55bb5f8.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CoNIC2022](../dataset-cards/r-bd0c4f252e0f15b8.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PAIP2021](../dataset-cards/r-d70a9df6fdec1cd1.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [HuBMAP](../dataset-cards/r-11bf79460ed4145c.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [NuCLS](../dataset-cards/r-86e10afb29d0e89e.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PAIP2020](../dataset-cards/r-557e38ac7804b407.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CoNSeP](../dataset-cards/r-84503767a2cab2cc.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [LC25000](../dataset-cards/r-cafde5da9e4f68bb.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CRC100K](../dataset-cards/r-7d8ba9a4bee1099f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [warwick](../dataset-cards/r-bc851226e8f6ed4b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CRAG](../dataset-cards/r-512999406907024a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Lung and Colon Histopathology](../dataset-cards/r-77dcbced177eae83.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Colorectal Histology MNIST](../dataset-cards/r-ad678f3ead81b105.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PAIP 2023](../dataset-cards/r-f6673bc60a63464f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [OCELOT2023](../dataset-cards/r-790ccf3948ef4b6c.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PAIP2023](../dataset-cards/r-ee0e4f5f82ac27ee.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CPTAC-COAD](../dataset-cards/r-e5ae432d93705d9f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CODEX imaging of HCC](../dataset-cards/r-29706bfebe04ba57.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [RadImageNet (Subset: US)](../dataset-cards/r-9717cd8e0f96c60f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CLUST15](../dataset-cards/r-a8dd5ec59a4c5db5.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Kavsir](../dataset-cards/r-c82c7fa161c9ba89.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoSlam](../dataset-cards/r-19c8d782618aa93f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EAD19](../dataset-cards/r-44a5eb65131fc8d3.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoCV2020-Sub Challenge1](../dataset-cards/r-28d3d9ed143d19c7.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis15](../dataset-cards/r-51e520b784566061.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Surgical tool detection challenge (m2cai16-tool)](../dataset-cards/r-f48bf95b416d2c94.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AIDA-E_1](../dataset-cards/r-b2126b24d93f3931.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AIDA-E_3](../dataset-cards/r-d6cc06fcec0d697b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ISBI-AIDA-CECI](../dataset-cards/r-9daca6413c6c1edc.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SUN-SEG](../dataset-cards/r-de0f6b61f88daa6c.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [HyperKvasir](../dataset-cards/r-c9c5ceac9442f926.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Gastrointestinal Image ANAlysis (GIANA)](../dataset-cards/r-aeee670f784b73e2.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis 2015 - APDCV](../dataset-cards/r-b78022e807972b25.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ISBI-AIDA-EMIBS](../dataset-cards/r-bec6b82b47fd2e3b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ISBI-AIDA-GCICS](../dataset-cards/r-7a59c432290a06ab.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ColonINST](../dataset-cards/r-c34a1b63e1e7e42d.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ColonVQA](../dataset-cards/r-4131746ec0011d7b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [HuSHeM](../dataset-cards/r-3e8fee1e1adcd93e.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AREN0534](../dataset-cards/r-a255d44a07358af5.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CMB-CRC](../dataset-cards/r-fbbf9511b177fe6a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [TotalSegmentator](../dataset-cards/r-6b292a5d2dc36e8d.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/37795137/) |
| [AutoPET](../dataset-cards/r-a3cacf203dc6d7b9.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AutoPET II](../dataset-cards/r-b10ff5178a534a31.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [ULS23](../dataset-cards/r-e5cd5b47690d0f89.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://uls23.grand-challenge.org/evaluation-procedure/) |
| [DeepLesion](../dataset-cards/r-bd39d3adf1204f8d.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/) |
| [CT-ORG](../dataset-cards/r-d7d4ddf2002ff168.md) | abdominal CT | fully_verified | 18 | Mixed coverage. Some images originate in LiTS. | [1](https://www.cancerimagingarchive.net/collection/ct-org/) |
| [SegTHOR](../dataset-cards/r-60105cd9528d2c64.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [AbdomenAtlas](../dataset-cards/r-b5f5bdc092e283a5.md) | abdominal CT | partial | 11 | Unversioned import. Paper and public distribution use different denominators. | [1](https://pubmed.ncbi.nlm.nih.gov/39116766/) [2](https://github.com/MrGiovanni/SuPreM) [3](https://www.zongweiz.com/dataset) |
| [CT-RATE](../dataset-cards/r-b98240912f889a48.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [M3D](../dataset-cards/r-5d79201f59ea149e.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AMOS22](../dataset-cards/r-ef8eca9ffb5a4bed.md) | multiple modalities | partial | 15 | Original catalogue URL retained for version checks. | [1](https://arxiv.org/abs/2206.08023) [2](https://zenodo.org/records/10992155) |
| [AMOS-MM](../dataset-cards/r-b7a00151d932b583.md) | multiple modalities | partial | 9 | Challenge design. The complete modality breakdown and released payload require confirmation. | [1](https://zenodo.org/records/10992155) |
| [FLARE21](../dataset-cards/r-52a42cd843f3c584.md) | abdominal CT | partial | 14 | Organ segmentation | [1](https://github.com/JunMa11/FLARE/blob/main/README.md) [2](https://flare.grand-challenge.org/Data/) [3](https://github.com/JunMa11/FLARE) |
| [FLARE22](../dataset-cards/r-6d500f4558304150.md) | abdominal CT | partial | 15 | Organ segmentation | [1](https://github.com/JunMa11/FLARE/blob/main/README.md) [2](https://flare22.grand-challenge.org/Dataset/) [3](https://github.com/JunMa11/FLARE) |
| [FLARE23](../dataset-cards/r-db76f69c2c6a55ce.md) | abdominal CT | partial | 10 | Organ segmentation · Tumour segmentation | [1](https://github.com/JunMa11/FLARE/blob/main/README.md) [2](https://codalab.lisn.upsaclay.fr/competitions/12239) [3](https://github.com/JunMa11/FLARE) |
| [WORD](../dataset-cards/r-60777b866ace05e7.md) | abdominal CT | partial | 16 | Segmentation | [1](https://arxiv.org/abs/2111.02403) [2](https://github.com/Luoxd1996/RAOS) [3](https://github.com/HiLab-git/WORD) |
| [RAOS](../dataset-cards/r-20822f2ed9f03764.md) | multiple modalities | partial | 9 | Segmentation | [1](https://github.com/Luoxd1996/RAOS) |
| [SLIVER07](../dataset-cards/r-c6cbe037bd6a787b.md) | abdominal CT | partial | 9 | Segmentation | [1](https://sliver07.grand-challenge.org/) |
| [LiTS](../dataset-cards/r-3cd268e9762c791b.md) | abdominal CT | partial | 17 | Online publication 2022, print 2023. Seven sites. Both targets share scans. Original catalogue URL retained for version checks. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) [2](https://arxiv.org/pdf/2106.05735) [3](https://hdl.handle.net/10754/665793#page=7) [4](https://www.cancerimagingarchive.net/collection/ct-org/) |
| [Pancreas-CT](../dataset-cards/r-1da80a4b0c3ec020.md) | abdominal CT | partial | 15 | Crops 25 and 70 duplicate case 2. Archive summary and current files differ. | [1](https://www.cancerimagingarchive.net/collection/pancreas-ct/) [2](https://hdl.handle.net/10754/665793#page=7) [3](https://flare.grand-challenge.org/Data/) |
| [CHAOS CT](../dataset-cards/r-d7fee76dbd7c5f42.md) | abdominal CT | partial | 12 | Segmentation | [1](https://zenodo.org/records/3431873) |
| [CHAOS MRI](../dataset-cards/r-282f0ace85b9372b.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [KiTS19](../dataset-cards/r-1515c2195ec2c03b.md) | abdominal CT | partial | 19 | Kidney segmentation · Tumour segmentation | [1](https://arxiv.org/abs/1904.00445) [2](https://kits.lib.umn.edu/) [3](https://kits-challenge.org/kits23/) [4](https://hdl.handle.net/10754/665793#page=7) |
| [KiTS21](../dataset-cards/r-59fa5fa3abf1cb2f.md) | abdominal CT | partial | 11 | Segmentation | [1](https://github.com/neheller/kits21) [2](https://kits-challenge.org/kits23/) |
| [KiTS23](../dataset-cards/r-763546dd3733edab.md) | abdominal CT | partial | 16 | Segmentation | [1](https://kits-challenge.org/kits23/) |
| [KiPA22](../dataset-cards/r-887105efbf0ae4c8.md) | multiple modalities | partial | 9 | Segmentation | [1](https://kipa22.grand-challenge.org/) |
| [AbdomenCT-1K](../dataset-cards/r-f42afee4a8243029.md) | abdominal CT | partial | 15 | Segmentation | [1](https://hdl.handle.net/10754/665793#page=7) [2](https://github.com/JunMa11/AbdomenCT-1K) |
| [MSD03-Liver](../dataset-cards/r-b1390c95a282393b.md) | abdominal CT | partial | 16 | Decathlon preprint. | [1](https://arxiv.org/pdf/2106.05735) [2](https://flare.grand-challenge.org/Data/) [3](https://medicaldecathlon.com/index.html) |
| [MSD06-Lung](../dataset-cards/r-219cbc57314c6bc7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MSD07-Pancreas](../dataset-cards/r-a3f65060c57e1860.md) | abdominal CT | partial | 16 | Decathlon preprint. The published split 282 + 139 differs from the stated 420 volumes. Reconciliation pending. | [1](https://arxiv.org/pdf/2106.05735) [2](https://hdl.handle.net/10754/665793#page=7) [3](https://flare.grand-challenge.org/Data/) [4](https://medicaldecathlon.com/index.html) |
| [MSD08-HepaticVessel](../dataset-cards/r-eabf170b18932411.md) | abdominal CT | partial | 16 | Decathlon preprint. | [1](https://arxiv.org/pdf/2106.05735) [2](https://medicaldecathlon.com/index.html) |
| [MSD09-Spleen](../dataset-cards/r-e020c88026b4f715.md) | abdominal CT | partial | 16 | Decathlon preprint. | [1](https://arxiv.org/pdf/2106.05735) [2](https://hdl.handle.net/10754/665793#page=7) [3](https://flare.grand-challenge.org/Data/) [4](https://medicaldecathlon.com/index.html) |
| [MSD10-Colon](../dataset-cards/r-9c830a93834f354b.md) | abdominal CT | partial | 16 | Decathlon preprint. | [1](https://arxiv.org/pdf/2106.05735) [2](https://medicaldecathlon.com/index.html) |
| [EXACT09](../dataset-cards/r-f37d3a0826ce36c9.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LOLA11](../dataset-cards/r-b8a76611beda89e3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LUNA16](../dataset-cards/r-aa8a2bf4eadd8659.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ATM'22](../dataset-cards/r-faaeb3230649814f.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [AIIB23](../dataset-cards/r-dd7548803f646b5d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [BIMCV COVID-19+](../dataset-cards/r-53266cf66bba7b0c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID-19-AR](../dataset-cards/r-f4cc892abbdae0c5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CT Images in COVID-19](../dataset-cards/r-3da189c62ae6b621.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Chest CT Scans with COVID-19](../dataset-cards/r-b27f1fce06641862.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MIDRC-RICORD-1a](../dataset-cards/r-353c34ed8c9c6a91.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID-19-20 Lung CT Lesion Segmentation Challenge](../dataset-cards/r-006efcb409431999.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID-19-NY-SBU](../dataset-cards/r-cd14f5102f5d741d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID19-CT-1000](../dataset-cards/r-066a5688cdb34d0c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MIDRC-RICORD-1B](../dataset-cards/r-51aaf51ad38d91bf.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [STOIC2021](../dataset-cards/r-68cb56e8e37690d7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COVID-19 CT scans](../dataset-cards/r-86e249431fb99a72.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [COV19-CT-DB](../dataset-cards/r-e427311cdd12b72b.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LNQ2023](../dataset-cards/r-0c7957e51046899e.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Parse2022](../dataset-cards/r-f411dc72dbc9feb5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LNDb](../dataset-cards/r-414bc10a7bb29c47.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [FUMPE](../dataset-cards/r-f1c9d976761ee838.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [InSTANCE2022](../dataset-cards/r-d72d68f9ce1c3d67.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ISLES 2024](../dataset-cards/r-5c8c4347796b47c7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HaN-Seg](../dataset-cards/r-ebae820a7a185ce0.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [SegRap2023](../dataset-cards/r-e4ae5ebf311540e0.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [PDDCA](../dataset-cards/r-8f814eb935b6a20a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [StructSeg2019 Task 1](../dataset-cards/r-f15397500abe60db.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [StructSeg2019 Task 2](../dataset-cards/r-f22ce5a1d69ef020.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [StructSeg2019 Task 3](../dataset-cards/r-f58dec11c3b6eb74.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [StructSeg2019 Task 4](../dataset-cards/r-0ba9ea65b0ef877a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Learn2Reg Lung CT](../dataset-cards/r-c7a75507d7298935.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Learn2Reg NLST](../dataset-cards/r-b2aba8f511fdbb54.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Learn2Reg Abdomen CT-CT](../dataset-cards/r-5d0c7c8070ec09ca.md) | abdominal CT | partial | 9 | Image registration | [1](https://learn2reg.grand-challenge.org/Datasets/) |
| [Learn2Reg Abdomen MR-CT](../dataset-cards/r-fc2996915736a0ad.md) | multiple modalities | partial | 9 | Multimodal registration | [1](https://learn2reg.grand-challenge.org/Datasets/) |
| [Continuous Registration](../dataset-cards/r-451fc2e7f9d23c4c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Continuous Registration DIRLAB](../dataset-cards/r-6087dfcc0fd030da.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Continuous Registration EMPIRE](../dataset-cards/r-b64cf4098595c5b5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HECKTOR 2020](../dataset-cards/r-d9657b32fc80c686.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HECKTOR 2021](../dataset-cards/r-9530a5ba125e7156.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HECKTOR 2022](../dataset-cards/r-687a98250bf59de3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [VerSe19](../dataset-cards/r-773655dec54155ee.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [VerSe20](../dataset-cards/r-8d8071dc4668d604.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CTSpine1K](../dataset-cards/r-d55b5e4f42a5c339.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CTPelvic1K](../dataset-cards/r-2dda9da1b6531312.md) | abdominal CT | partial | 9 | Segmentation | [1](https://github.com/MIRACLE-Center/CTPelvic1K) |
| [RibFrac2020](../dataset-cards/r-4b08a3322ca45e44.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [BTCV Abdomen](../dataset-cards/r-6cc77189496164a5.md) | abdominal CT | partial | 8 | UNETR documents a 30-subject research subset. Synapse did not expose a full manifest. Original catalogue URL retained for version checks. | [1](https://arxiv.org/pdf/2103.10504) |
| [BTCV Cervical](../dataset-cards/r-d80501602e975ade.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [ACRIN-HNSCC-FDG-PET-CT (ACRIN 6685)](../dataset-cards/r-4c306c8c8a6a402d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ACRIN-DSC-MR-Brain (ACRIN 6677)](../dataset-cards/r-8e2097b0c78e9cec.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ACRIN-FLT-Breast (ACRIN 6688)](../dataset-cards/r-8d18216e69775a26.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ACRIN-FMISO-Brain (ACRIN 6684)](../dataset-cards/r-0fcd11c5d786320b.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ACRIN-NSCLC-FDG-PET (ACRIN 6668)](../dataset-cards/r-3d1c7df26234a722.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [AREN0532](../dataset-cards/r-b35bf08c5b1e5a39.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0532-Tumor-Annotations](../dataset-cards/r-1d31da6c43d6fdaf.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0533](../dataset-cards/r-e52e1c38b1adabd9.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/aren0533/) |
| [AREN0533-Tumor-Annotations](../dataset-cards/r-6c984447b57c2d0d.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=140312904) |
| [AREN0534](../dataset-cards/r-95f54161830a7920.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/aren0534/) |
| [AHOD0831](../dataset-cards/r-93c95405f4c3e6a5.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AHOD0831-Tumor-Annotations](../dataset-cards/r-f9c500ce2f9d3a53.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [HNSCC-3DCT-RT](../dataset-cards/r-e80a7d5201d857e8.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HNSCC](../dataset-cards/r-3dc523c7de3981eb.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CT COLONOGRAPHY](../dataset-cards/r-b2294bee1df89c43.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/ct-colonography/) |
| [CT-Lymph-Nodes](../dataset-cards/r-7d6aaca8528040f8.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/ct-lymph-nodes/) |
| [CC-Radiomics-Phantom](../dataset-cards/r-b697c8c18f5870a0.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CC-Radiomics-Phantom-2](../dataset-cards/r-4f3a854ebfd05241.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CC-Radiomics-Phantom-3](../dataset-cards/r-d2aa315535191c74.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CC-Tumor Heterogeneity](../dataset-cards/r-1255935a6875ff8c.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cc-tumor-heterogeneity/) |
| [TCGA-BLCA](../dataset-cards/r-b194c424cec92d28.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-blca/) |
| [TCGA-COAD](../dataset-cards/r-c2f3af5d26ef9b6d.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-coad/) |
| [TCGA-ESCA](../dataset-cards/r-1d9e2bb51ece5688.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TCGA-HNSC](../dataset-cards/r-dca180e1733864c7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TCGA-KICH](../dataset-cards/r-8b6a5f904d4f27a3.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-KIRC](../dataset-cards/r-ab0a4dfc81ddce1b.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-kirc/) |
| [TCGA-KIRC-Radiogenomics](../dataset-cards/r-5659ea92f43d6f44.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-KIRP](../dataset-cards/r-a3510377c80d8bd8.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TCGA-LIHC](../dataset-cards/r-221efd96868c0a34.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-lihc/) |
| [TCGA-LUAD](../dataset-cards/r-510b207fdc689aa3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TCGA-LUSC](../dataset-cards/r-d122e2fc2f5b0dbf.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TCGA-OV](../dataset-cards/r-e33296b9a1d4905c.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-ov/) |
| [TCGA-OV-Radiogenomics](../dataset-cards/r-259663a5a1fab273.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-OV-Proteogenomics](../dataset-cards/r-e13b804d7115f94e.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-PRAD](../dataset-cards/r-971fe3345c44050f.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-READ](../dataset-cards/r-ec08ecdb28afb55e.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-read/) |
| [TCGA-SARC](../dataset-cards/r-e02ca84db8c3e968.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-sarc/) |
| [TCGA-UCEC](../dataset-cards/r-a3831c8078bdcc2f.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-ucec/) |
| [CPTAC-CCRCC](../dataset-cards/r-1c78ccd94d52ddf2.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-ccrcc/) |
| [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CPTAC-GBM](../dataset-cards/r-37e8d76849d14b98.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CPTAC-HNSCC](../dataset-cards/r-59ddd759ca809952.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CPTAC-LSCC](../dataset-cards/r-ae4a89eeb373ae47.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CPTAC-LUAD](../dataset-cards/r-f1f14f9dd0d63675.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CPTAC-PDA](../dataset-cards/r-f7e0ebb3377cd778.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-f8083c5ac2414ce8.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CPTAC-UCEC](../dataset-cards/r-ed0c109614fa9e19.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-ucec/) |
| [NSCLC-Radiomics](../dataset-cards/r-447f19981448a332.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NSCLC-Radiomics-Genomics](../dataset-cards/r-7edcccff57b9063e.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NSCLC-Radiogenomics](../dataset-cards/r-95e667f0643b3761.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NSCLC-Cetuximab (RTOG-0617)](../dataset-cards/r-14c9c65a241ac841.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NSCLC-Radiomics-Interobserver1](../dataset-cards/r-5bb73d4468524820.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-CRC](../dataset-cards/r-5b5dadb3f0165dd4.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CMB-GEC](../dataset-cards/r-79901dc929ab8554.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CMB-LCA](../dataset-cards/r-f396338e698ca0f4.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CMB-MEL](../dataset-cards/r-3864d07a1bcfb66d.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CMB-MML](../dataset-cards/r-8c0fc47a4848b9d3.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [CMB-PCA](../dataset-cards/r-a19f0806c5ae12f7.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Crowds-Cure-2017](../dataset-cards/r-b0b60a6024c15f93.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Crowds-Cure-2018](../dataset-cards/r-3215c28a79ae3ce5.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [QIN-Breast](../dataset-cards/r-01c915f2d244c340.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIN-HEADNECK](../dataset-cards/r-3e159f855289ad80.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIN LUNG CT](../dataset-cards/r-84e03e3e77f3bd17.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIBA CT-1C](../dataset-cards/r-f0f57b6a75a10d89.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [QIBA-VolCT-1B](../dataset-cards/r-2db0f233aaebeb6e.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIBA-CT-Liver-Phantom](../dataset-cards/r-d4c202e72c6c430f.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Multi-Modality Vertebra Recognition](../dataset-cards/r-1983b26f00e62b94.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [xVertSeg](../dataset-cards/r-b6fd74b97d7f0404.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Computational Methods and Clinical Applications for Spine Imaging](../dataset-cards/r-7aa648ba7cd3ca58.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ACNS0332](../dataset-cards/r-b8dc0a5e7afe0a13.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [AHEP0731](../dataset-cards/r-6130dcd45188bec1.md) | mixed collection | component_only | 0 | Hepatic response assessment and chest CT have different roles. Abdominal CT count unresolved. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [Anti-PD-1 Lung](../dataset-cards/r-b8b37ca19edb31c9.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-cc0433994b86efce.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [BREAST-DIAGNOSIS](../dataset-cards/r-2efe81be39f275ac.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CALGB50303](../dataset-cards/r-a548a18f0f45f2a8.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://www.cancerimagingarchive.net/collection/calgb50303/) |
| [ELCAP Public Lung Image Database](../dataset-cards/r-ee4b3e148be98538.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [GLIS-RT](../dataset-cards/r-48ea85f66cb5bcda.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HEAR-EU](../dataset-cards/r-ab75fd5539bdc4b6.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Head-Neck Cetuximab (RTOG 0522)](../dataset-cards/r-3d3be8ed6ecb947c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Head-Neck-PET-CT](../dataset-cards/r-0adba3a7e1fc4fe3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Head-Neck-Radiomics-HN1](../dataset-cards/r-1688fb207b566570.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LCTSC](../dataset-cards/r-878b7ea009f94896.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LDCT-and-Projection-data](../dataset-cards/r-b29df58c2b366b3a.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://www.cancerimagingarchive.net/collection/ldct-and-projection-data/) |
| [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Lung-PET-CT-Dx](../dataset-cards/r-6c1d95b7682ca8aa.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LungCT-Diagnosis](../dataset-cards/r-2fb79ef7ab49c834.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [National Lung Screening Trial (NLST)](../dataset-cards/r-50a88ba855f11a9a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [OPC-Radiomics](../dataset-cards/r-e2d75f149dfd061c.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Parkinson](../dataset-cards/r-2bdac9228108093b.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Pediatric-CT-SEG](../dataset-cards/r-670ac49a91da2b9a.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/pediatric-ct-seg/) |
| [Public Lung Database To Address Drug Response](../dataset-cards/r-d33a1f0e914c05f3.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QIDW](../dataset-cards/r-2c95ca8c45d9b1f2.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RIDER Lung PET-CT](../dataset-cards/r-527207dd22f5dd18.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [SMIR Full Body CT](../dataset-cards/r-7ce8e97c58d69289.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [SPIE-AAPM Lung CT Challenge](../dataset-cards/r-685b2ecb96b7e33f.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Vestibular-Schwannoma-SEG](../dataset-cards/r-9b5edf094f7fc3c9.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MM-WHS](../dataset-cards/r-2d4bba301c0b4930.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Soft-tissue-Sarcoma](../dataset-cards/r-9e7e02b935d72421.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Seg Soft Tissue](../dataset-cards/r-90dfb9a3bfe30662.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Left Atrial Wall Thickness Challenge](../dataset-cards/r-c43a71c33c1feb01.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MELA22](../dataset-cards/r-25027fcf0e8a32a3.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Head and Neck Auto Segmentation Challenge](../dataset-cards/r-9473ba5d2d58c8f1.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RSNA STR Pulmonary Embolism Detection](../dataset-cards/r-078c97b6bb456e6f.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [KNIGHT](../dataset-cards/r-7e88a6f48dca17c4.md) | mixed collection | component_only | 0 | Case IDs 0–299 and 400–499 are listed for the prior classification challenge. | [1](https://kits-challenge.org/kits23/) |
| [Data Science Bowl 2017](../dataset-cards/r-8482643510da8f1a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [OSIC Pulmonary Fibrosis Progression](../dataset-cards/r-85c66bd231e96b00.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [The Visible Human Project](../dataset-cards/r-85a57a0b4b7f6f5e.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [ABCs](../dataset-cards/r-927139589ba35f8f.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MATCH](../dataset-cards/r-83ed9fe4e5d8fc92.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CTVIE19](../dataset-cards/r-f0e5be5653fe3387.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ImageCLEFtuberculosis 2018](../dataset-cards/r-a5cdc9c4fbff2dfb.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ImageCLEF 2017 Tuberculosis](../dataset-cards/r-fec7082b862c58ea.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [fastPET-LD](../dataset-cards/r-82bfb95bb32139bf.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Low Dose CT](../dataset-cards/r-0a46cf79534eb47a.md) | mixed collection | component_only | 0 | CT component only. Abdominal series count unresolved. | [1](https://www.aapm.org/GrandChallenge/LowDoseCT/) |
| [LUMIC](../dataset-cards/r-85a0ad1a8de30978.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CAD-PE](../dataset-cards/r-c0f6fa7d5c6953f5.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ANODE09](../dataset-cards/r-ffb93a09738080d5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [VESSEL12](../dataset-cards/r-bf70571a68939fe5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RIDER Lung CT](../dataset-cards/r-d0aef039628b45b7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [OpenKBP](../dataset-cards/r-1e3f559f8652bad9.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CT-vs-PET-Ventilation-Imaging](../dataset-cards/r-27b95d9757fd7766.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [HCC-TACE-Seg](../dataset-cards/r-9152a541a7e4d66c.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/hcc-tace-seg/) |
| [MOOD 2022-abdominal](../dataset-cards/r-045475719e0bd5d6.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [StageII-Colorectal-CT](../dataset-cards/r-001f1335f19c6b9b.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/stageii-colorectal-ct/) |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-23fb0f88611320e3.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [4D-Lung](../dataset-cards/r-d00a4cba05706b4e.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Lung Phantom](../dataset-cards/r-1c6750e115da7040.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NaF PROSTATE](../dataset-cards/r-a2fb1584b843e5b9.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [EndoVis 2022 - P2ILF 3D-CT](../dataset-cards/r-07804dc01f2f694a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Finding and Measuring Lungs in CT Data](../dataset-cards/r-69f5221a9804907a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [SynthRAD2023](../dataset-cards/r-111f0b8127c2faae.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [IACTA-EST2023](../dataset-cards/r-f915d2c62f7e2b34.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ISBI2023 challenge - APIS](../dataset-cards/r-b6f2ae337c43f421.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [AUTO-RTP](../dataset-cards/r-7c20afd97f750965.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Subsolid Nodules](../dataset-cards/r-18e7f0e3d8fa8811.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [DICOM-LIDC-IDRI-Nodules](../dataset-cards/r-2825936c3afc2d8d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Burdenko-GBM-Progression](../dataset-cards/r-fafb9593620f594b.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [PDMR-833975-119-R](../dataset-cards/r-e361943d4550e667.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [APOLLO-5-LSCC](../dataset-cards/r-46b9566d71216e02.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [APOLLO-5-LUAD](../dataset-cards/r-f21539a62582b323.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [APOLLO-5-ESCA](../dataset-cards/r-5ce83a3acc2cb9ff.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [APOLLO-5-PAAD](../dataset-cards/r-b1656b3cc1b65240.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [APOLLO-5-THYM](../dataset-cards/r-26ed0e62dc382622.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-32677c53f7409ecf.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [LUAD-CT-Survival](../dataset-cards/r-beab487b7d6899b7.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [ARAR0331](../dataset-cards/r-c4cf8686993e9741.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [GammaKnife-Hippocampal](../dataset-cards/r-eda586547cf9d474.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [A091105](../dataset-cards/r-5413b998166ca935.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Colorectal-Liver-Metastases](../dataset-cards/r-d35398359f07932e.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/colorectal-liver-metastases/) |
| [Head-Neck-CT-Atlas](../dataset-cards/r-2f59b57d07fa5cac.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [NRG-1308 (RTOG 1308)](../dataset-cards/r-6256412425c2ba66.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Phantom FDA](../dataset-cards/r-e45769e832f18385.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [CTpred-Sunitinib-panNET](../dataset-cards/r-740b8cf886450f31.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/ctpred-sunitinib-pannet/) |
| [CALGB50303-Tumor-Annotations](../dataset-cards/r-9a1f90f7f7929e15.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [RIDER-LungCT-Seg](../dataset-cards/r-a1a4b9d7fc11b4bb.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [PleThora](../dataset-cards/r-d97284088c252bac.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MRI-DIR](../dataset-cards/r-0025d0284741ee16.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Ivy Glioblastoma Atlas Project (IvyGAP)](../dataset-cards/r-c58ab1db3647428d.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RIDER Pilot](../dataset-cards/r-32f0f8fa6abd80d2.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [RADCURE](../dataset-cards/r-d3b86bab52d3cd31.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [Adrenal-ACC-Ki67-Seg](../dataset-cards/r-49c0a19219d6db2c.md) | mixed collection | component_only | 0 | Collection or subset denominator only. | [1](https://www.cancerimagingarchive.net/collection/adrenal-acc-ki67-seg/) |
| [Prostate-Anatomical-Edge-Cases](../dataset-cards/r-c5d8c393e7b282ee.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [3D-IRCADb](../dataset-cards/r-bb5703b9f30789a6.md) | abdominal CT | partial | 9 | Segmentation | [1](https://www.ircad.fr/research/data-sets/liver-segmentation-3d-ircadb-01/) |
| [SEG.A. 2023](../dataset-cards/r-8af6914ecf9db3a3.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [P2ILF](../dataset-cards/r-87c011dab5120934.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [SynthStrip](../dataset-cards/r-35f259590b1343d5.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [MOOD](../dataset-cards/r-caf8a5ce94094588.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [PENGWIN2024-Task1](../dataset-cards/r-33c8710eb8eae591.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TriALS2024-Task1](../dataset-cards/r-f87f6c170592baf1.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TriALS2024-Task2](../dataset-cards/r-bd8c60ee65aff283.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [National Lung Screening Trial (NLST) 2D-Pathology](../dataset-cards/r-a9e61c2f00389070.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [QUBIQ2021 3D CT](../dataset-cards/r-1dc7c831f17623d6.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [orCaScore](../dataset-cards/r-b08acb9e8046f102.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [INSPECT](../dataset-cards/r-c7fcd4c3ff2f044a.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [BIMCV-R](../dataset-cards/r-ba61cb0b55f85ba8.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [Mandibular-CT-Dataset](../dataset-cards/r-6968c74c5f6d6a19.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Semi-TeethSeg](../dataset-cards/r-754acd2a8d7df740.md) | excluded | excluded | 0 | Imported target outside abdominal CT. |  |
| [TotalSegmentator MRI](../dataset-cards/r-99c7e9ee666fa0f8.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PDMR-BL0293-F563](../dataset-cards/r-72e40299169ccae7.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PDMR-292921-168-R](../dataset-cards/r-109c007fd4a46ba9.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PDMR-997537-175-T](../dataset-cards/r-a536097a687762c3.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PDMR-425362-245-T](../dataset-cards/r-2bafd39c2f0c44e9.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PDMR-521955-158-R4](../dataset-cards/r-33b65991a1368e4a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ATLAS2023](../dataset-cards/r-b8e8cadb8d798d95.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [LLD-MMR2023](../dataset-cards/r-937b0a9f38500af6.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [WBMR-NF](../dataset-cards/r-e068f224f354ea28.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SPPIN2023](../dataset-cards/r-7e0b814778641873.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [AutoPET](../dataset-cards/r-e47c2942894a9957.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AutoPET II](../dataset-cards/r-1a06c5a65bc64b39.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0532](../dataset-cards/r-cd3cec5451c2eb9c.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0534](../dataset-cards/r-a1b4de780e456816.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/aren0534/) |
| [AHOD0831-Tumor-Annotations](../dataset-cards/r-f5ee7e4b893717ae.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-KIRP](../dataset-cards/r-3c9adf4288697be3.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [TCGA-LIHC](../dataset-cards/r-32c933172111f8f1.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/tcga-lihc/) |
| [CPTAC-PDA](../dataset-cards/r-1e07f92ff325135c.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-a3839fd6b60e006c.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CMB-CRC](../dataset-cards/r-905f9c59450109bf.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AHEP0731](../dataset-cards/r-0bfd0a510c5a10f2.md) | mixed collection | component_only | 0 | Hepatic response assessment and chest CT have different roles. Abdominal CT count unresolved. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [CALGB50303](../dataset-cards/r-b901d7bc56b1cf0b.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [fastPET-LD](../dataset-cards/r-70eac69a2b93196d.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [PDMR-833975-119-R](../dataset-cards/r-fdb38d31f434a80b.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0532](../dataset-cards/r-5b486f2c2a6a299f.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0533](../dataset-cards/r-6d2dc417cbc2ae15.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/aren0533/) |
| [AREN0533-Tumor-Annotations](../dataset-cards/r-e2b8a096b1c48337.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AREN0534](../dataset-cards/r-507ddf0dc86c739f.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/aren0534/) |
| [CPTAC-PDA](../dataset-cards/r-1ae1ebc12cda026b.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-704135b7ac9e2642.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CMB-CRC](../dataset-cards/r-fbb7d88e92c2f7c5.md) | review queue | unresolved | 0 | Abdominal CT series coverage, edition or primary evidence pending. See the original record. |  |
| [AHEP0731](../dataset-cards/r-7a2cf7c09b17d2f8.md) | mixed collection | component_only | 0 | Hepatic response assessment and chest CT have different roles. Abdominal CT count unresolved. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [Pancreatic-CT-CBCT-SEG](../dataset-cards/r-86a91275107f2d93.md) | multiple modalities | partial | 12 | Deformable registration | [1](https://www.cancerimagingarchive.net/collection/pancreatic-ct-cbct-seg/) |
| [Pelvic-Reference-Data](../dataset-cards/r-20a4ee931932fdaa.md) | mixed collection | component_only | 0 | Archive lists CT and this location. Joint series coverage and subject counts remain unresolved. | [1](https://www.cancerimagingarchive.net/collection/pelvic-reference-data/) |
| [CholecT50](../dataset-cards/r-cec623fed2d14156.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CholecTriplet 2021](../dataset-cards/r-144e662f40a21850.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis 2018-SWAS](../dataset-cards/r-43d123c191533689.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis 2019-SWSA](../dataset-cards/r-7d8fc51f4ad2fb2d.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [m2cai16-tool](../dataset-cards/r-9b0c18e520fc7586.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SAGES-CVS](../dataset-cards/r-1dfac672d77b1fda.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [m2cai16-workflow](../dataset-cards/r-a9ee1166ebe0125e.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CholecTriplet2022](../dataset-cards/r-66dc631c6da0520e.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [m2cai16-tool-locations](../dataset-cards/r-df123fcd0c52257a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [GIANA](../dataset-cards/r-23779951aa9c8b86.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis 2022-SimCol-to-3D](../dataset-cards/r-4cbbc19a4c7732e4.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [KBD](../dataset-cards/r-250067903134ed08.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [ROBUST-MIS](../dataset-cards/r-7b9e63e09d0ea6d6.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis22-P2ILF](../dataset-cards/r-c467c9a9ec48af07.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SegCol](../dataset-cards/r-572ec375676f0fed.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis23-SurgToolLoc](../dataset-cards/r-14f048f697840995.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [EndoVis18-RSS](../dataset-cards/r-6ee2093879bd48a7.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [PhaKIR](../dataset-cards/r-7198f7b10296369b.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SurgVU](../dataset-cards/r-7c090ba3d1b185fb.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CholecSeg8k](../dataset-cards/r-63b8064da6b410a6.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [CholecInstanceSeg](../dataset-cards/r-137eb5483194e203.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [Endoscapes2023](../dataset-cards/r-736bae8333ef7e3a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [The Dresden Surgical Anatomy Dataset](../dataset-cards/r-bddbd412e873a13a.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [HiSWA-RLLS](../dataset-cards/r-5cbca508a6fb72dc.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [HyperKvasir](../dataset-cards/r-99f7fa16c868f353.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |
| [SUN-SEG](../dataset-cards/r-e6337a77b6c1d7f0.md) | excluded | excluded | 0 | Imported modality, anatomical target or phantom setting outside clinical abdominal CT. Parent archives can include other modalities. |  |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [AbdomenAtlas](https://pubmed.ncbi.nlm.nih.gov/39116766/) | Paper cohort | volumes | 20460 |
| [AbdomenAtlas](https://pubmed.ncbi.nlm.nih.gov/39116766/) | Approximate paper count | masks | 673000 |
| [AbdomenAtlas](https://github.com/MrGiovanni/SuPreM) | AbdomenAtlas 1.1 | volumes | 9262 |
| [AbdomenAtlas](https://github.com/MrGiovanni/SuPreM) | Anatomical labels in 1.1 | classes | 25 |
| [AMOS22](https://arxiv.org/abs/2206.08023) | CT | scans | 500 |
| [AMOS22](https://arxiv.org/abs/2206.08023) | MRI | scans | 100 |
| [AMOS-MM](https://zenodo.org/records/10992155) | Challenge design across partitions | cases | 2300 |
| [FLARE22](https://flare22.grand-challenge.org/Dataset/) | Labelled training | cases | 50 |
| [FLARE22](https://flare22.grand-challenge.org/Dataset/) | Unlabelled training | cases | 2000 |
| [FLARE23](https://codalab.lisn.upsaclay.fr/competitions/12239) | Training | volumes | 4000 |
| [FLARE23](https://codalab.lisn.upsaclay.fr/competitions/12239) | Partial labels | volumes | 2200 |
| [FLARE23](https://codalab.lisn.upsaclay.fr/competitions/12239) | Unlabelled | volumes | 1800 |
| [WORD](https://arxiv.org/abs/2111.02403) | Across 150 volumes | slices | 30495 |
| [RAOS](https://github.com/Luoxd1996/RAOS) | Clinical CT component | scans | 413 |
| [LiTS](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) | Training | volumes | 131 |
| [LiTS](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) | Test | volumes | 70 |
| [Pancreas-CT](https://www.cancerimagingarchive.net/collection/pancreas-ct/) | Original description | scans | 82 |
| [Pancreas-CT](https://www.cancerimagingarchive.net/collection/pancreas-ct/) | Current segmentation table | masks | 80 |
| [CHAOS CT](https://zenodo.org/records/3431873) | Training | cases | 20 |
| [CHAOS CT](https://zenodo.org/records/3431873) | Test | cases | 20 |
| [KiTS19](https://kits.lib.umn.edu/) | Public development | scans | 210 |
| [KiTS19](https://kits.lib.umn.edu/) | Held out | scans | 90 |
| [KiTS21](https://kits-challenge.org/kits23/) | Training IDs 00000 through 00299 | cases | 300 |
| [KiTS23](https://kits-challenge.org/kits23/) | Full challenge | cases | 599 |
| [KiTS23](https://kits-challenge.org/kits23/) | Training | cases | 489 |
| [KiTS23](https://kits-challenge.org/kits23/) | Test | cases | 110 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | LiTS | cases | 201 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | KiTS | cases | 300 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | MSD spleen | cases | 61 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | MSD pancreas | cases | 420 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | NIH | cases | 80 |
| [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) | Nanjing | cases | 50 |
| [Learn2Reg Abdomen CT-CT](https://learn2reg.grand-challenge.org/Datasets/) | Training | cases | 30 |
| [Learn2Reg Abdomen CT-CT](https://learn2reg.grand-challenge.org/Datasets/) | Test | cases | 20 |
| [Learn2Reg Abdomen MR-CT](https://learn2reg.grand-challenge.org/Datasets/) | CT and MR pairs | pairs | 16 |
| [Learn2Reg Abdomen MR-CT](https://learn2reg.grand-challenge.org/Datasets/) | Unpaired CT or MR | scans | 90 |
| [BTCV Abdomen](https://arxiv.org/pdf/2103.10504) | UNETR evaluation pool | subjects | 30 |
