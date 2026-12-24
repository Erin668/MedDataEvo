# Brain MRI verification audit

[Evolution](brain_mri_evolution.md) · [Field evidence](../data/exports/brain_mri_verified.jsonl) · [Changes](../data/exports/brain_mri_corrections.csv) · [Lineage](../data/exports/brain_mri_lineage.jsonl) · [Statistics](../analysis/brain_mri/statistics.json)

Screened 443 imported JSON rows representing 428 release records. README copies are excluded from the denominator. Screening covers MR sections and cross-category modality, anatomy and family matches. A candidate is not proof of MRI availability. The unresolved queue includes possible non-brain controls.

**140 partial reviews, 66 component-only records, 3 unresolved, 219 excluded, 0 fully verified.** A partial review establishes individual fields only. 131 records have 234 changed field comparisons including terminology normalization, missing values and exclusions. 10 releases have 24 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/brain_mri_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. Counts retain the source unit and edition. Programme totals, scan sessions, volumes, maps and task views cannot be added. PET views do not establish MRI linkage. The JSONL lists claim IDs and review methods. Indexed excerpts support only the text visible from the cited source. Component entries and downstream studies cannot certify a mirror or a complete release. A protocol describes planned evaluation only. TCIA dates use version 1 timestamps where specified. Limited evidence may establish a name, licence or related publication alone. It does not confirm every MRI series. Clinical specialty uses the catalogue category for brain imaging. The graph includes external analytical views without creating new releases. Paper dates include preprints. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| 3D MR Datasets | 231 |
| 3D CT Datasets | 84 |
| 3D PET Datasets | 39 |
| 3D Ultrasound Datasets | 23 |
| MRI Datasets | 22 |
| CT Datasets | 10 |
| Histopathology | 7 |
| X-ray Datasets | 5 |
| PET | 5 |
| 3D Other Datasets | 5 |
| Ultrasound | 4 |
| Others | 3 |
| Microscopy | 2 |
| Dermoscopy | 1 |
| Endoscopy | 1 |
| Video Datasets | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 12 |
| release_year | 18 |
| medical_specialty | 111 |
| anatomical_region | 116 |
| disease | 70 |
| imaging_modality | 124 |
| number_of_patients | 12 |
| number_of_images | 2 |
| number_of_volumes | 3 |
| number_of_frames | 0 |
| number_of_videos | 0 |
| input_structure | 68 |
| output_structure | 32 |
| annotation_type | 32 |
| annotation_granularity | 25 |
| original_tasks | 51 |
| original_data_source | 1 |
| subsequent_tasks | 9 |
| access_type | 15 |
| licence | 13 |
| dataset_name | 80 |
| representation | 6 |
| supervision | 14 |
| target_capabilities | 12 |
| sample_representation | 23 |
| number_of_qa_pairs | 0 |
| number_of_annotators | 2 |
| official_split | 0 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [MED-NODE](../dataset-cards/r-70132a8bbaa7b2fc.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [RSNA Intracranial Hemorrhage Detection](../dataset-cards/r-db1ba9faf4d3cd1e.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Cranium Image Dataset](../dataset-cards/r-7581588e800ea91c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [The Visible Human Project](../dataset-cards/r-2c9f7a9b14af0301.md) | component | component_only | 0 | NLM documents a specimen head subset. Imported view and protocol match unresolved. | [1](https://www.nlm.nih.gov/research/visible/mri.html) |
| [Brain CT Images with ICH Masks](../dataset-cards/r-785d5b32e224b3bf.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-GEC](../dataset-cards/r-af79519cc860fb3b.md) | excluded | excluded | 0 | No specific brain MRI component established in the imported indication. |  |
| [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) | component | component_only | 0 | MR is listed in a 66-subject multimodal collection. Brain-specific counts and view identity are unresolved. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CMB-PCA](../dataset-cards/r-e3d4ba085a4bda58.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [APOLLO-5](../dataset-cards/r-730708513544dd78.md) | excluded | excluded | 0 | No brain target identified in the imported anatomy or indication. |  |
| [QUBIQ2020](../dataset-cards/r-67919da98c8e0cde.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QUBIQ2021_2D_CT](../dataset-cards/r-ce7d1f57ab105fbf.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [IRMA X-ray](../dataset-cards/r-e4645f5775149f62.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [KNOAP2020](../dataset-cards/r-dd23ac8ba8f561e5.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [DENTEX](../dataset-cards/r-8e26574f23eb4d55.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AHOD0831](../dataset-cards/r-57157a76a16122eb.md) | excluded | excluded | 0 | No brain target identified in the imported anatomy or indication. |  |
| [AREN0534](../dataset-cards/r-2615d0a3415fedf1.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [braimMRI](../dataset-cards/r-0ee616ee4e1f8d21.md) | limited evidence | partial | 2 | Catalogue name only. The page did not establish anatomy, labels or a cohort count. | [1](https://tianchi.aliyun.com/dataset/127459) |
| [Brain-MRI](../dataset-cards/r-1f80cd8659bb0f5d.md) | review queue | unresolved | 0 | Tianchi listing lacks accessible source metadata for this review. |  |
| [SpinalDisease2020](../dataset-cards/r-6ebb2ba05edaa483.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [The Visible Human Project](../dataset-cards/r-cdc7ee8d1cc0340a.md) | component | component_only | 0 | NLM documents a specimen head subset. Imported view and protocol match unresolved. | [1](https://www.nlm.nih.gov/research/visible/mri.html) |
| [ImageCLEF 2016](../dataset-cards/r-1c11c51bb44eb5d8.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [CMB-CRC](../dataset-cards/r-198c5fda736ec9e0.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [CMB-MML](../dataset-cards/r-39745bf928fb82fb.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [CMB-PCA](../dataset-cards/r-4e3843dfe6bbdb81.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ICDC-Glioma (GLIOMA01)_3D-MR](../dataset-cards/r-3b69c7d5faece774.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [Prostate Fused-MRI-Pathology](../dataset-cards/r-8d4db1d2ec8698dc.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Cardiac Atrial Images](../dataset-cards/r-29e4b1abbb8d404f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-LCA](../dataset-cards/r-42fded8d1bcb7458.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [Prostate-MRI](../dataset-cards/r-8cf70a5707855b46.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [AREN0532](../dataset-cards/r-300862689d1754a6.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [ImageCLEF 2015](../dataset-cards/r-042358a366fe1ce8.md) | excluded | excluded | 0 | No documented brain MRI indication in the imported metadata. |  |
| [RadImageNet (Subset: MR)](../dataset-cards/r-a01c1f8b7cc339c0.md) | component | component_only | 0 | The collection includes MRI and neurological imaging. The parent total covers CT and ultrasound too. | [1](https://pubmed.ncbi.nlm.nih.gov/36204533/) |
| [QUBIQ2020](../dataset-cards/r-ed109dbb871d2ebb.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QUBIQ2021_2D_MR](../dataset-cards/r-ccce6d0387bfca90.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Breast Cancer Seg](../dataset-cards/r-427448f3a93fa293.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-GEC](../dataset-cards/r-db9ce831e9a2e83a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-PCA](../dataset-cards/r-fd0b544813ae6dc4.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TUPAC](../dataset-cards/r-a12aa14c7e19fa8b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Prostate Fused-MRI-Pathology](../dataset-cards/r-c2dd53033641e637.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-MEL](../dataset-cards/r-c12cfe1615bd875c.md) | component | component_only | 0 | MR is listed in a 66-subject multimodal collection. Brain-specific counts and view identity are unresolved. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CREMI](../dataset-cards/r-71a035efaaab0612.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [B-ALL Classification](../dataset-cards/r-b274b74e613b9efc.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-GEC](../dataset-cards/r-3117e097c4b58380.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-MEL](../dataset-cards/r-67bae33f394536a3.md) | component | component_only | 0 | MR is listed in a 66-subject multimodal collection. Brain-specific counts and view identity are unresolved. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [ADDI ALZHEIMER'S DETECTION CHALLENGE](../dataset-cards/r-de3cf9964318cf2c.md) | excluded | excluded | 0 | Clock drawing features for dementia classification. | [1](https://www.aicrowd.com/challenges/addi-alzheimers-detection-challenge) |
| [BigNeuron](../dataset-cards/r-9b08e9bc63652bb6.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Br35H](../dataset-cards/r-4f6b32b73d566ec6.md) | review queue | unresolved | 0 | Author notebook located. Identity of the imported mirror remains unresolved. | [1](https://www.kaggle.com/code/ahmedhamada0/brain-tumor-detection-br35h) [2](https://www.kaggle.com/datasets/ahmedhamada0/brain-tumor-detection) |
| [CT-ORG](../dataset-cards/r-d7d4ddf2002ff168.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [M3D](../dataset-cards/r-5d79201f59ea149e.md) | component | component_only | 0 | Image-text and instruction-response pairs have distinct units. Brain MRI coverage unresolved. | [1](https://arxiv.org/abs/2404.00578) |
| [AMOS22](../dataset-cards/r-ef8eca9ffb5a4bed.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [RAOS](../dataset-cards/r-20822f2ed9f03764.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CHAOS MRI](../dataset-cards/r-282f0ace85b9372b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [COVID-19-NY-SBU](../dataset-cards/r-cd14f5102f5d741d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [InSTANCE2022](../dataset-cards/r-d72d68f9ce1c3d67.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ISLES 2024](../dataset-cards/r-5c8c4347796b47c7.md) | component | component_only | 0 | Predict post-treatment infarction using pretreatment imaging and clinical data. Check MRI timing before treating it as an input. | [1](https://isles-24.grand-challenge.org/) |
| [HaN-Seg](../dataset-cards/r-ebae820a7a185ce0.md) | excluded | excluded | 0 | No specific brain MRI component established in the imported indication. |  |
| [PDDCA](../dataset-cards/r-8f814eb935b6a20a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Learn2Reg Abdomen MR-CT](../dataset-cards/r-fc2996915736a0ad.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Continuous Registration](../dataset-cards/r-451fc2e7f9d23c4c.md) | component | component_only | 0 | Participants are directed to original data sources. Brain task membership needs confirmation. | [1](https://continuousregistration.grand-challenge.org/rules/) |
| [ACRIN-HNSCC-FDG-PET-CT (ACRIN 6685)](../dataset-cards/r-4c306c8c8a6a402d.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [ACRIN-DSC-MR-Brain (ACRIN 6677)](../dataset-cards/r-8e2097b0c78e9cec.md) | multiple modalities | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/acrin-dsc-mr-brain/) |
| [ACRIN-FMISO-Brain (ACRIN 6684)](../dataset-cards/r-0fcd11c5d786320b.md) | multiple modalities | partial | 6 | Archive subjects across all listed components. MRI subset size may differ. | [1](https://www.cancerimagingarchive.net/collection/acrin-fmiso-brain/) |
| [AREN0532](../dataset-cards/r-b35bf08c5b1e5a39.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0532-Tumor-Annotations](../dataset-cards/r-1d31da6c43d6fdaf.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0533](../dataset-cards/r-e52e1c38b1adabd9.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0533-Tumor-Annotations](../dataset-cards/r-6c984447b57c2d0d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0534](../dataset-cards/r-95f54161830a7920.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AHOD0831](../dataset-cards/r-93c95405f4c3e6a5.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [HNSCC](../dataset-cards/r-3dc523c7de3981eb.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CC-Tumor Heterogeneity](../dataset-cards/r-1255935a6875ff8c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-BLCA](../dataset-cards/r-b194c424cec92d28.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) | multiple modalities | partial | 6 | Mixed modality collection. Archive totals must not be used as MRI denominators. | [1](https://www.cancerimagingarchive.net/collection/tcga-gbm/) |
| [TCGA-HNSC](../dataset-cards/r-dca180e1733864c7.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [TCGA-KICH](../dataset-cards/r-8b6a5f904d4f27a3.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-KIRC](../dataset-cards/r-ab0a4dfc81ddce1b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-KIRC-Radiogenomics](../dataset-cards/r-5659ea92f43d6f44.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-KIRP](../dataset-cards/r-a3510377c80d8bd8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) | multiple modalities | partial | 7 | Mixed modality collection. Archive totals must not be used as MRI denominators. | [1](https://www.cancerimagingarchive.net/collection/tcga-lgg/) |
| [TCGA-LIHC](../dataset-cards/r-221efd96868c0a34.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-OV](../dataset-cards/r-e33296b9a1d4905c.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [TCGA-PRAD](../dataset-cards/r-971fe3345c44050f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-READ](../dataset-cards/r-ec08ecdb28afb55e.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-SARC](../dataset-cards/r-e02ca84db8c3e968.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-UCEC](../dataset-cards/r-a3831c8078bdcc2f.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CPTAC-CCRCC](../dataset-cards/r-1c78ccd94d52ddf2.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) | excluded | excluded | 0 | No specific brain MRI component established in the imported indication. |  |
| [CPTAC-GBM](../dataset-cards/r-37e8d76849d14b98.md) | multiple modalities | partial | 6 | Archive subjects across all listed components. MRI subset size may differ. | [1](https://www.cancerimagingarchive.net/collection/cptac-gbm/) |
| [CPTAC-HNSCC](../dataset-cards/r-59ddd759ca809952.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CPTAC-LUAD](../dataset-cards/r-f1f14f9dd0d63675.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-PDA](../dataset-cards/r-f7e0ebb3377cd778.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-SAR](../dataset-cards/r-f8083c5ac2414ce8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-UCEC](../dataset-cards/r-ed0c109614fa9e19.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-CRC](../dataset-cards/r-5b5dadb3f0165dd4.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-GEC](../dataset-cards/r-79901dc929ab8554.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-LCA](../dataset-cards/r-f396338e698ca0f4.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CMB-MML](../dataset-cards/r-8c0fc47a4848b9d3.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-PCA](../dataset-cards/r-a19f0806c5ae12f7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Crowds-Cure-2018](../dataset-cards/r-3215c28a79ae3ce5.md) | component | component_only | 0 | Multiple anatomical targets include brain. Sequence assignment unresolved. | [1](https://www.cancerimagingarchive.net/analysis-result/crowds-cure-2018/) |
| [QIN-Breast](../dataset-cards/r-01c915f2d244c340.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Multi-Modality Vertebra Recognition](../dataset-cards/r-1983b26f00e62b94.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ACNS0332](../dataset-cards/r-b8dc0a5e7afe0a13.md) | multiple modalities | partial | 6 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/collection/acns0332/) |
| [AHEP0731](../dataset-cards/r-6130dcd45188bec1.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-cc0433994b86efce.md) | excluded | excluded | 0 | No specific brain MRI component established in the imported indication. |  |
| [BREAST-DIAGNOSIS](../dataset-cards/r-2efe81be39f275ac.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [GLIS-RT](../dataset-cards/r-48ea85f66cb5bcda.md) | multiple modalities | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/glis-rt/) |
| [Parkinson](../dataset-cards/r-2bdac9228108093b.md) | component | component_only | 0 | MRI procedure manual for Parkinson disease research. Imported phase uncertain. | [1](https://www.ppmi-info.org/sites/default/files/docs/PPMI_002_MRI_Imaging_Manual_Final_v1.0_20250122_Executed-1.pdf#page=6) |
| [QIDW](../dataset-cards/r-2c95ca8c45d9b1f2.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Vestibular-Schwannoma-SEG](../dataset-cards/r-9b5edf094f7fc3c9.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/vestibular-schwannoma-seg/) |
| [MM-WHS](../dataset-cards/r-2d4bba301c0b4930.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Soft-tissue-Sarcoma](../dataset-cards/r-9e7e02b935d72421.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Seg Soft Tissue](../dataset-cards/r-90dfb9a3bfe30662.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [Left Atrial Wall Thickness Challenge](../dataset-cards/r-c43a71c33c1feb01.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Head and Neck Auto Segmentation Challenge](../dataset-cards/r-9473ba5d2d58c8f1.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [The Visible Human Project](../dataset-cards/r-85a57a0b4b7f6f5e.md) | component | component_only | 0 | NLM documents a specimen head subset. Imported view and protocol match unresolved. | [1](https://www.nlm.nih.gov/research/visible/mri.html) |
| [ABCs](../dataset-cards/r-927139589ba35f8f.md) | multiple modalities | partial | 8 | Postoperative MRI and planning CT for brain radiotherapy. | [1](https://abcs.mgh.harvard.edu/index.php/data/data-description) |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-23fb0f88611320e3.md) | component | component_only | 0 | De-identification evaluation collection. Brain-specific composition unconfirmed. | [1](https://www.cancerimagingarchive.net/collection/pseudo-phi-dicom-data/) |
| [SynthRAD2023](../dataset-cards/r-111f0b8127c2faae.md) | component | component_only | 0 | Radiotherapy MRI and CT. One centre lacked MR scans in the first brain task. | [1](https://zenodo.org/records/7260705) |
| [IACTA-EST2023](../dataset-cards/r-f915d2c62f7e2b34.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ISBI2023 challenge - APIS](../dataset-cards/r-b6f2ae337c43f421.md) | multiple modalities | partial | 5 | The challenge distinguishes CT localization from MRI delineation. | [1](https://bivl2ab.uis.edu.co/challenges/apis) |
| [Burdenko-GBM-Progression](../dataset-cards/r-fafb9593620f594b.md) | multiple modalities | partial | 6 | Archive subjects across all listed components. MRI subset size may differ. | [1](https://www.cancerimagingarchive.net/collection/burdenko-gbm-progression/) |
| [PDMR-833975-119-R](../dataset-cards/r-e361943d4550e667.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ARAR0331](../dataset-cards/r-c4cf8686993e9741.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [GammaKnife-Hippocampal](../dataset-cards/r-eda586547cf9d474.md) | multiple modalities | partial | 6 | Archive subjects across all listed components. MRI subset size may differ. | [1](https://www.cancerimagingarchive.net/collection/gammaknife-hippocampal/) |
| [A091105](../dataset-cards/r-5413b998166ca935.md) | excluded | excluded | 0 | Imported target outside brain MRI. |  |
| [Head-Neck-CT-Atlas](../dataset-cards/r-2f59b57d07fa5cac.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CTpred-Sunitinib-panNET](../dataset-cards/r-740b8cf886450f31.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MRI-DIR](../dataset-cards/r-0025d0284741ee16.md) | excluded | excluded | 0 | Imported target outside brain MRI. |  |
| [Ivy Glioblastoma Atlas Project (IvyGAP)](../dataset-cards/r-c58ab1db3647428d.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/ivygap/) |
| [P2ILF](../dataset-cards/r-87c011dab5120934.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [SynthStrip](../dataset-cards/r-35f259590b1343d5.md) | component | component_only | 0 | Synthetic training images generated from anatomical segmentations for skull stripping. | [1](https://pubmed.ncbi.nlm.nih.gov/35842095/) |
| [MOOD](../dataset-cards/r-caf8a5ce94094588.md) | component | component_only | 0 | Brain MRI and abdominal CT proposed for anomaly detection. Imported edition unconfirmed. | [1](https://zenodo.org/records/6362313) |
| [TotalSegmentator MRI](../dataset-cards/r-99c7e9ee666fa0f8.md) | component | component_only | 0 | 59 anatomical structures. The brain-specific contribution is unresolved. | [1](https://arxiv.org/abs/2405.19492) |
| [ACDC](../dataset-cards/r-63c7051904b8ae3d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [M&Ms](../dataset-cards/r-f1b957f17252bbbf.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [M&Ms-2](../dataset-cards/r-8efc717bc071052d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [LAScarQS 2022](../dataset-cards/r-05fc48d989be3528.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [LAScarQS++ 2024](../dataset-cards/r-f53493f8a61f993b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MyoPS2020](../dataset-cards/r-d5fb1099fd17d783.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MyoPS++ 2024](../dataset-cards/r-bdb79f4b1df9d5ec.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [WHS++ 2024](../dataset-cards/r-5bbc88a1762b69a3.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CuRIOUS2018-MR FLAIR](../dataset-cards/r-5d688721cddf3825.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2018-US](../dataset-cards/r-e86d3e2ca41ce006.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2018-MR T1W](../dataset-cards/r-55bfb7dbc36ba2d7.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2019-MR-FLAIR](../dataset-cards/r-5ca3df4ec0a62e82.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019](../dataset-cards/r-b47078936e73a47b.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019 US](../dataset-cards/r-a33446f2a5bdcf48.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019-MR T1W](../dataset-cards/r-7571cb081046b26c.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2022](../dataset-cards/r-6c26baa8381ab00c.md) | multiple modalities | partial | 7 | Shared coordinate frame. MRI and ultrasound category views must not be summed. | [1](https://curious2022.grand-challenge.org/data/) |
| [CrossMoDA2021](../dataset-cards/r-e60170cbdf0b6d84.md) | brain MRI | partial | 10 | Training contrasts are unpaired. Only ceT1 has training labels. | [1](https://arxiv.org/abs/2201.02831) |
| [CrossMoDA2022](../dataset-cards/r-60a3d3d911ce92ab.md) | limited evidence | partial | 3 | CrossMoDA series report describes changes in target definition. | [1](https://arxiv.org/abs/2506.12006) |
| [CrossMoDA2023](../dataset-cards/r-ef7dfd65bd2f21ed.md) | limited evidence | partial | 3 | CrossMoDA series report describes changes in target definition. | [1](https://arxiv.org/abs/2506.12006) |
| [OASIS-1](../dataset-cards/r-bb080ec13730ca35.md) | brain MRI | partial | 12 | Three or four within-session T1 acquisitions per participant. Unverified edition dates and rights remain open where absent. | [1](https://pubmed.ncbi.nlm.nih.gov/17714011/) [2](https://sites.wustl.edu/oasisbrains/request-access/) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [OASIS-2](../dataset-cards/r-10f8601c1ba13fe3.md) | brain MRI | partial | 14 | At least two visits per participant separated by at least one year. Unverified edition dates and rights remain open where absent. | [1](https://pubmed.ncbi.nlm.nih.gov/19929323/) [2](https://sites.wustl.edu/oasisbrains/request-access/) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [OASIS-3](../dataset-cards/r-00db7d2d668c6e7d.md) | brain MRI | partial | 12 | Knight ADRC retrospective compilation. The site subgroup counts sum to 1377, one below the headline. Unverified edition dates and rights remain open where absent. | [1](https://sites.wustl.edu/oasisbrains/home/oasis-3/) [2](https://sites.wustl.edu/oasisbrains/request-access/) [3](https://www.medrxiv.org/content/10.1101/2019.12.13.19014902v1.full.pdf#page=19) [4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [Learn2Reg OASIS](../dataset-cards/r-9e0dc3a1ac34744d.md) | brain MRI | partial | 10 | Labels assess correspondence between subjects. Pairs are not independent participants. | [1](https://arxiv.org/pdf/2112.04489) |
| [Learn2Reg Hippocampus MR](../dataset-cards/r-70bdbad50fb56cae.md) | brain MRI | partial | 10 | Labels assess correspondence between subjects. Pairs are not independent participants. | [1](https://arxiv.org/pdf/2112.04489) |
| [Learn2Reg LUMIR](../dataset-cards/r-e8925d8db98dda23.md) | component | component_only | 0 | OpenBHB provides T1 scans for unlabelled registration. Resolve LUMIR versus the distinct ultrasound task before assigning a modality. | [1](https://learn2reg.grand-challenge.org/learn2reg-2024/) |
| [PROMISE09](../dataset-cards/r-80db79fc9a5cabbb.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PROMISE12](../dataset-cards/r-df4a906863a65695.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Prostate-3T](../dataset-cards/r-95a903ea1303d03e.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Prostate-Diagnosis](../dataset-cards/r-d05b05245254a2d9.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PROSTATEx](../dataset-cards/r-aef3240b1e9e02b3.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PROSTATEx-2](../dataset-cards/r-ed2e99d3118b3725.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIN Breast DCE-MR](../dataset-cards/r-cc72e6743be03e77.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIN-SARCOMA](../dataset-cards/r-ffd4e714343c8ec8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIN GBM Treatment Response](../dataset-cards/r-831023f2596dee8a.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/qin-gbm-treatment-response/) |
| [QIN-BRAIN-DSC-MR](../dataset-cards/r-50a180b4f762132f.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/qin-brain-dsc-mri/) |
| [QIN-PROSTATE-Repeatability](../dataset-cards/r-d6e27f3031fc7d0e.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIN-BREAST-02](../dataset-cards/r-7b8409c1a4a2640c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Prostate-MR-US-Biopsy](../dataset-cards/r-cd5984161b11c30d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Prostate MR Segmentation Dataset](../dataset-cards/r-a39d516caedef73a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PROSTATEx-Seg-Zones](../dataset-cards/r-021a0de0b30a2d5d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PROSTATEx-Seg-HiRes](../dataset-cards/r-7c7371c9c7b0746a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PI-CAI](../dataset-cards/r-a9bbd09b75b09081.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [$$-RegPro2023](../dataset-cards/r-f892a99de7fdc0cd.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [SKI10](../dataset-cards/r-525bce73f01d1aef.md) | excluded | excluded | 0 | Imported target outside brain MRI. |  |
| [TADPOLE](../dataset-cards/r-b2e3f1f0b2699937.md) | multiple modalities | partial | 13 | Forecasts use historical observations. D4 size was prospective in this protocol. Unverified edition dates and rights remain open where absent. | [1](https://arxiv.org/pdf/1805.03909) |
| [MSSEG-2](../dataset-cards/r-93e3fa1fb0f25ee0.md) | brain MRI | partial | 12 | New lesions require paired time points. | [1](https://pubmed.ncbi.nlm.nih.gov/42168373/) |
| [MSSEG 2016](../dataset-cards/r-2aa1f9fff1da7bbf.md) | brain MRI | partial | 14 | Seven experts delineated lesions with T2 checks. | [1](https://pubmed.ncbi.nlm.nih.gov/34563682/) |
| [MSSEG 2008](../dataset-cards/r-d515edeab9da85d7.md) | component | component_only | 0 | A domain adaptation study describes 20 training scans in the 2008 challenge. Original deposit match unresolved. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6413299/) |
| [Cam-CAN](../dataset-cards/r-1e8de7c678f433f5.md) | multiple modalities | partial | 4 | Phase 2 includes MRI, MEG, physiology and cognitive measures. | [1](https://camcan-archive.mrc-cbu.cam.ac.uk/dataaccess/) |
| [ISLES 2015](../dataset-cards/r-35f4d13d352886dd.md) | brain MRI | partial | 5 | Distinct SISS and SPES subchallenges. | [1](https://pubmed.ncbi.nlm.nih.gov/27475911/) |
| [ISLES 2016](../dataset-cards/r-87f3d274c5811d97.md) | brain MRI | partial | 7 | Multispectral outcome prediction benchmark. | [1](https://pubmed.ncbi.nlm.nih.gov/30271370/) |
| [ISLES 2017](../dataset-cards/r-2bda49b8992f6294.md) | brain MRI | partial | 7 | Multispectral outcome prediction benchmark. | [1](https://pubmed.ncbi.nlm.nih.gov/30271370/) |
| [ISLES 2018](../dataset-cards/r-0646ba6a9af7aebc.md) | multiple modalities | partial | 6 | Diffusion MRI informs the reference. Do not treat all available modalities as predictors. | [1](https://www.isles-challenge.org/ISLES2018/) |
| [ISLES 2022](../dataset-cards/r-6eb63a0c48cb918d.md) | brain MRI | partial | 15 | Acute and subacute stroke segmentation. | [1](https://www.nature.com/articles/s41597-022-01875-5) |
| [ISLES 2024](../dataset-cards/r-075a2b7776e95601.md) | component | component_only | 0 | Predict post-treatment infarction using pretreatment imaging and clinical data. Check MRI timing before treating it as an input. | [1](https://isles-24.grand-challenge.org/) |
| [WMH](../dataset-cards/r-fce90d488d7a76ec.md) | brain MRI | partial | 12 | Manual training masks and multi-scanner testing. | [1](https://pubmed.ncbi.nlm.nih.gov/30908194/) |
| [BraTS 2012](../dataset-cards/r-6d0e16727ad3de1e.md) | brain MRI | partial | 7 | Expert contours reused in later editions. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) [2](https://www.smir.ch/BRATS/Start2012) |
| [BraTS 2013](../dataset-cards/r-fec89a5b5c2de718.md) | brain MRI | partial | 7 | Expert contours reused in later editions. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| [BraTS 2014](../dataset-cards/r-d88ed9fe0dd748f4.md) | brain MRI | partial | 7 | TCIA pre- and postoperative mixture with algorithm-fused masks. Excluded from the later curated series. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) [2](https://www.smir.ch/BRATS/Start2014) |
| [BraTS 2015](../dataset-cards/r-f93cf6105591be38.md) | brain MRI | partial | 7 | TCIA pre- and postoperative mixture with algorithm-fused masks. Excluded from the later curated series. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| [BraTS 2016](../dataset-cards/r-813df8ecfefa7d84.md) | brain MRI | partial | 7 | TCIA pre- and postoperative mixture with algorithm-fused masks. Excluded from the later curated series. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| [BraTS 2017](../dataset-cards/r-89edee14609910df.md) | brain MRI | partial | 13 | Task eligibility varies. No pooling across tasks or editions. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/sbia/brats2017/data.html) |
| [BraTS 2018](../dataset-cards/r-51271cf519f4dd14.md) | brain MRI | partial | 14 | Task eligibility varies. No pooling across tasks or editions. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2018/data.html) |
| [BraTS 2019](../dataset-cards/r-320c5602722fcaf1.md) | brain MRI | partial | 15 | Uncertainty maps are model outputs evaluated against segmentation references. Survival eligibility is separate. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2019/data.html) [2](https://www.med.upenn.edu/cbica/brats2019/tasks.html) [3](https://arxiv.org/pdf/2112.10074#page=9) |
| [BraTS 2020](../dataset-cards/r-feee7d07a204cbf0.md) | brain MRI | partial | 15 | Uncertainty maps are model outputs evaluated against segmentation references. Survival eligibility is separate. Unverified edition dates and rights remain open where absent. | [1](https://www.med.upenn.edu/cbica/brats2020/data.html) [2](https://www.med.upenn.edu/cbica/brats2020/tasks.html) [3](https://arxiv.org/pdf/2112.10074#page=9) |
| [BraTS 2021](../dataset-cards/r-389325d568023d7b.md) | brain MRI | partial | 13 | Task eligibility varies. No pooling across tasks or editions. Unverified edition dates and rights remain open where absent. | [1](https://arxiv.org/abs/2107.02314) |
| [BraTS 2022](../dataset-cards/r-423c2da854ccfd4f.md) | brain MRI | partial | 5 | Protocol specifies 2021 training data and independent evaluation cohorts. Planned evaluation is not evidence of delivery. Unverified edition dates and rights remain open where absent. | [1](https://zenodo.org/records/6362180/files/TheBrainTumorSegmentationChallenge%282022ContinuousUpdates%26GeneralizabilityAssessment%29_03-16-2022_10-27-47.pdf?download=1#page=19) |
| [BraTS 2023](../dataset-cards/r-364332e2efdba5ca.md) | component | component_only | 0 | Paediatric high-grade glioma segmentation on pre- and post-contrast T1, T2 and FLAIR. No extrapolation to adult tracks. Unverified edition dates and rights remain open where absent. | [1](https://arxiv.org/pdf/2305.17033) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [MSD01 BrainTumour](../dataset-cards/r-743de744bac02da8.md) | brain MRI | partial | 14 | The challenge describes 750 multiparametric examples across 19 institutions. | [1](https://arxiv.org/pdf/2106.05735) [2](https://www.nature.com/articles/s41467-022-30695-9) |
| [MSD02 Heart](../dataset-cards/r-ab0d8f8dae8c4484.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MSD04 Hippocampus](../dataset-cards/r-c3f323eedc97d73b.md) | brain MRI | partial | 13 | The text reports 195 source images. Table counts refer to hippocampal volumes. | [1](https://arxiv.org/pdf/2106.05735) |
| [MSD05 Prostate](../dataset-cards/r-9525468fbed74b25.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [FeTA 2021](../dataset-cards/r-27135cc79ffb41ab.md) | brain MRI | partial | 14 | Single-centre fetal segmentation. | [1](https://arxiv.org/abs/2204.09573) |
| [FeTA 2022](../dataset-cards/r-1a1667f80d94d55b.md) | brain MRI | partial | 14 | Two training centres and two additional unseen test centres. | [1](https://arxiv.org/abs/2402.09463) |
| [fastMR](../dataset-cards/r-ec124541489bf37b.md) | component | component_only | 0 | Reconstruction from subsampled k-space. The 894 held-out scans belong to the 7299 scans. | [1](https://arxiv.org/abs/2012.06318) |
| [High Anisotropy MR](../dataset-cards/r-1e67a66b58401688.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [1000 Functional Connectomes Project](../dataset-cards/r-c8103e360deb62f7.md) | brain MRI | partial | 6 | Over 1200 resting-state datasets from 33 sites. | [1](https://fcon_1000.projects.nitrc.org/fcpClassic/FcpTable.html) |
| [Language Processing Children](../dataset-cards/r-b94babd602ee226a.md) | brain MRI | partial | 1 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds003604/) |
| [ISPY1 (ACRIN 6657)](../dataset-cards/r-1f4349c745061f2b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ACRIN-Contralateral-Breast-MR](../dataset-cards/r-875b0b54d63df928.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ACRIN 6698/I-SPY2 Breast DWI](../dataset-cards/r-78c5948db6fbc9ab.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ADNI](../dataset-cards/r-838263c515b3336c.md) | brain MRI | partial | 12 | ADNI1 structural protocols differ from later phases. Qualified users access QC-passing scans through IDA. Unverified edition dates and rights remain open where absent. | [1](https://adni.loni.usc.edu/data-samples/adni-data/neuroimaging/mri/) [2](https://adni.loni.usc.edu/about/) [3](https://adni.loni.usc.edu/data-samples/adni-data/) [4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [ADNIDOD](../dataset-cards/r-c47e0f523f37213e.md) | component | component_only | 0 | An analysis used MRI and PET for 89 subjects to study tau mismatch. The sample is not a full programme count. | [1](https://pubmed.ncbi.nlm.nih.gov/38552112/) |
| [ABVIB](../dataset-cards/r-46381294a368564b.md) | component | component_only | 0 | The head motion paper names the Aging Brain Vasculature, Ischemia, and Behavior study. No release-level count established. | [1](https://researchportal.tuni.fi/files/141057154/Human_Brain_Mapping_-_2025_-_Schilling_-_Head_Motion_in_Diffusion_Magnetic_Resonance_Imaging_Quantification_Mitigation.pdf#page=11) |
| [AIBL](../dataset-cards/r-927a5f56ebf0fb7d.md) | multiple modalities | partial | 5 | The AIBL imaging subset uses ADNI infrastructure. Hosting does not establish ADNI subject reuse. | [1](https://www.aibl.csiro.au/adni/index.html) |
| [AOMIC-ID1000](../dataset-cards/r-2140db96f80ab8c7.md) | brain MRI | partial | 6 | ID1000 is only one of three Amsterdam datasets. | [1](https://www.nature.com/articles/s41597-021-00870-6) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) [3](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003097/1.2.1/dataset_description.json) |
| [BOLD Verb Generation](../dataset-cards/r-d1312f099f6f9c65.md) | limited evidence | partial | 2 | The study links the OpenNeuro accession. Cohort counts are not transferred. | [1](https://pure.royalholloway.ac.uk/en/publications/functional-organisation-for-verb-generation-in-children-with-deve/) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003145/1.0.2/dataset_description.json) |
| [Brain Correlates of Math Development](../dataset-cards/r-c9dd87a1b9fc4d07.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds001486/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds001486/1.3.1/dataset_description.json) |
| [Brain Segmentation Testing Protocol](../dataset-cards/r-0097bfec04454614.md) | brain MRI | partial | 7 | Assessment of accuracy, reproducibility and sensitivity. | [1](https://www.nitrc.org/projects/bstp/) |
| [BrainMetShare](../dataset-cards/r-c2a7b7afd27bf03d.md) | brain MRI | partial | 8 | 156 whole-brain studies. A study is not necessarily a distinct patient. | [1](https://aimi.stanford.edu/datasets/brainmetshare) |
| [Breast-MR-NACT-Pilot](../dataset-cards/r-da0be017731ac740.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CAMR Rat Brain MR Data](../dataset-cards/r-4a9bd27caabb3824.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [Caltech Conte Center](../dataset-cards/r-e628ce91a3c6fadf.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds003798/versions/1.0.5) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003798/1.0.5/dataset_description.json) |
| [Cognitive Training](../dataset-cards/r-61ddece64d9a0f4f.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds002843/versions/1.0.1) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002843/1.0.1/dataset_description.json) |
| [Colin 3T/7T High-resolution Atlas](../dataset-cards/r-16e978e1adc56942.md) | limited evidence | partial | 4 | File release dated 5 June 2014. | [1](https://www.nitrc.org/frs/?group_id=825) |
| [Concrete Permuted Rule Operations](../dataset-cards/r-490b6f2468f2646d.md) | limited evidence | partial | 2 | The study links the OpenNeuro accession. Cohort counts are not transferred. | [1](https://www.nature.com/articles/s41467-022-28323-7) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003701/master/dataset_description.json) |
| [Cortical Myelin T1w/T2w](../dataset-cards/r-669b61bc57679ee5.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds003653/versions/1.0.0) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003653/1.0.0/dataset_description.json) |
| [Cross-Sectional Multidomain Lexical Processing](../dataset-cards/r-e5e86b2516abd378.md) | component | component_only | 0 | Anatomical images defaced using Pydeface. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002236/master/README) |
| [Prefrontal Cortex Development](../dataset-cards/r-b6996e280ea5a920.md) | limited evidence | partial | 2 | Study links the OpenNeuro accession. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8452307/) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003499/1.0.1/dataset_description.json) |
| [Duke-Breast-Cancer-MR](../dataset-cards/r-cc847a8e7008858b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Dynamic Passive Threat](../dataset-cards/r-a24dc1ce6c99b065.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds002320/versions/1.1.0/1.1.0) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002320/1.1.0/dataset_description.json) |
| [Emotion Regulation Ageing Brain](../dataset-cards/r-27a8ccce7cc98ee7.md) | limited evidence | partial | 2 | The OpenNeuro README explicitly identifies the reappraisal preprint. | [1](https://github.com/OpenNeuroDatasets/ds002620) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002620/1.0.0/dataset_description.json) |
| [Resting State Bilinguals](../dataset-cards/r-fbb1163361c76c99.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds001747/versions/1.1.0/metadata) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds001747/1.0.0/dataset_description.json) |
| [Brain Genomics Superstruct Project (GSP)](../dataset-cards/r-b581e22c370a7d47.md) | brain MRI | partial | 5 | Over 1500 participants with behavioral and imaging measures. | [1](https://www.neuroinfo.org/gsp) |
| [Human Connectome Project (HCP)](../dataset-cards/r-fea2f16efb577a13.md) | brain MRI | partial | 3 | S1200 is a scoped Young Adult release within the HCP programme. Counts and date do not describe all HCP projects. Unverified edition dates and rights remain open where absent. | [1](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) [2](https://dp.humanconnectome.org/study/hcp-young-adult/data-use-terms) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [IXI Dataset](../dataset-cards/r-b0a1aec386ed6147.md) | brain MRI | partial | 9 | Nearly 600 MR images is approximate. Channels include T1, T2, PD, angiography and diffusion. Unverified edition dates and rights remain open where absent. | [1](https://brain-development.org/ixi-dataset/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [KNOAP2020](../dataset-cards/r-e4851526ccd2fea7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [LGG-1p19qDeletion](../dataset-cards/r-16b9e1113d559c18.md) | brain MRI | partial | 7 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/collection/lgg-1p19qdeletion/) |
| [Lausanne TOF-MRA Aneurysm Cohort](../dataset-cards/r-3ace89f8f1057c4c.md) | brain MRI | partial | 7 | Lausanne University Hospital. The control group is counted separately. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003949/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003949/master/dataset_description.json) |
| [MASiVar](../dataset-cards/r-2402c29e3e05e0a6.md) | brain MRI | partial | 5 | Three sites and four scanners. | [1](https://pubmed.ncbi.nlm.nih.gov/34270123/) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003416/2.0.2/dataset_description.json) |
| [MIRIAD dataset](../dataset-cards/r-b597e9518fe3e2a0.md) | brain MRI | partial | 8 | Repeated scans over nine visits in the atrophy challenge. | [1](https://pubmed.ncbi.nlm.nih.gov/26275383/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [MPI-Leipzig Mind-Brain-Body](../dataset-cards/r-2032c93538e2656c.md) | multiple modalities | partial | 5 | The paper and repository describe different populations. No date-based inference of expansion. | [1](https://pubmed.ncbi.nlm.nih.gov/30747911/) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000221/master/README) [3](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000221/1.0.0/dataset_description.json) |
| [Cue Induced Craving MR](../dataset-cards/r-9015ab2c18f77521.md) | brain MRI | partial | 4 | Within-subject craving experiment. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003242/master/dataset_description.json) |
| [Children Adults Animated Film MR](../dataset-cards/r-76c4df31cc89651c.md) | component | component_only | 0 | Passive movie viewing with no explicit response task. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000228/master/README) |
| [Mouse rest multicentre](../dataset-cards/r-ad8f561ef53d380a.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [Multi-echo Cambridge](../dataset-cards/r-d0dca17bf5fbfdb5.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000258/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000258/1.0.0/dataset_description.json) |
| [NARPS](../dataset-cards/r-7622242540ddf041.md) | brain MRI | partial | 5 | Mixed-gambles experiment. | [1](https://www.nature.com/articles/s41597-019-0113-7) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds001734/master/dataset_description.json) |
| [Narratives](../dataset-cards/r-6e1f7769149b77c5.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002345/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002345/master/dataset_description.json) |
| [Naturalistic Neuroimaging Database](../dataset-cards/r-ec396a371de5d929.md) | brain MRI | partial | 5 | Film viewing with behavioural testing. | [1](https://www.nature.com/articles/s41597-020-00680-2) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds002837/2.0.0/dataset_description.json) |
| [Neurocognitive aging data release with behavioral](../dataset-cards/r-9c19810f8663de18.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds003592/versions/1.0.10) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003592/1.0.10/dataset_description.json) |
| [PETfrog](../dataset-cards/r-611acc7203881020.md) | component | component_only | 0 | PETfrog is listed among sources for a brain MRI pool. File-level PET/MRI pairing remains unresolved. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [Pragmatic Language](../dataset-cards/r-c7d2e07549b40807.md) | component | component_only | 0 | Six protocols combining neuroimaging and behavioural experiments. | [1](https://github.com/OpenNeuroDatasets/ds003481) |
| [REMBRANDT](../dataset-cards/r-830c0de7ea74920e.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/rembrandt/) |
| [SIMON Dataset](../dataset-cards/r-0ef59055fb9c40a4.md) | brain MRI | partial | 6 | One healthy volunteer scanned across sites. | [1](https://doi.org/10.15387/fcp_indi.retro.simon) |
| [SUDMEX CONN](../dataset-cards/r-2b87f046951ee2cf.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds003346/versions/1.1.1) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003346/master/dataset_description.json) |
| [Serum Grey Matter Cortical Thickness](../dataset-cards/r-e80b6bede4e6a505.md) | review queue | unresolved | 0 | Accession ds002380 needs primary evidence. Third-party indexes are insufficient. |  |
| [Speech disfluencies: Neurophysiological aspect in normal population](../dataset-cards/r-03cf100ce362e419.md) | limited evidence | partial | 2 | OpenNeuro BIDS dataset description, version 1.0.0. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003469/master/dataset_description.json) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003469/1.0.0/dataset_description.json) |
| [T1 Chronotype Sleep Study](../dataset-cards/r-08b3d9696c3c3a1b.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003826/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003826/3.0.0/dataset_description.json) |
| [TCGA-GBM-QI-Radiogenomics](../dataset-cards/r-122c585cc8473fe7.md) | brain MRI | partial | 8 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-qi-radiogenomics/) |
| [TCGA-GBM-Radiogenomics](../dataset-cards/r-fc1023f7c3366e4b.md) | limited evidence | partial | 4 | Radiologist assessments linked to TCGA-GBM. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-radiogenomics/) |
| [TCGA-BRCA](../dataset-cards/r-92a8178c87046fb5.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-CESC](../dataset-cards/r-5c34110eeda90d6d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-Breast-Radiogenomics](../dataset-cards/r-b8905314f0903cd8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [BraTS-TCGA-GBM](../dataset-cards/r-e1007e75608c624f.md) | brain MRI | partial | 19 | Preoperative MRI with segmentation labels and radiomic features. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) |
| [BraTS-TCGA-LGG](../dataset-cards/r-850fdab39ba5d432.md) | brain MRI | partial | 19 | Preoperative MRI with segmentation labels and radiomic features. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) |
| [TCGA-LGG-Mask](../dataset-cards/r-4f92b1645cde1316.md) | brain MRI | partial | 9 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-lgg-mask/) |
| [Stockholm Sleepy Brain Study](../dataset-cards/r-fdee3eb64e35adb2.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000201/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000201/1.0.3/dataset_description.json) |
| [Harm Avoidance Gray Matter](../dataset-cards/r-f6c2b9bd91113fd3.md) | brain MRI | partial | 4 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000202/master/README) |
| [Human Voice Areas](../dataset-cards/r-188fdf4916abfb04.md) | limited evidence | partial | 2 | OpenNeuro BIDS dataset description, version 1.0.0. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000158/master/dataset_description.json) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000158/1.0.0/dataset_description.json) |
| [UCLA Consortium for Neuropsychiatric Phenomics LA5c Study](../dataset-cards/r-b1a7bfa72c72cd70.md) | component | component_only | 0 | Participant metadata and separate preprocessed distribution. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000030/master/README) |
| [Washington University 120](../dataset-cards/r-fe4311546ab147cb.md) | brain MRI | partial | 5 | Repository README describes acquisition. Release snapshot not independently matched. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000243/master/README) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000243/master/dataset_description.json) |
| [White matter deficits in cocaine use disorder V1.0](../dataset-cards/r-a7ac01e3859e2bcc.md) | limited evidence | partial | 2 | Publication links the 1.0.0 accession. | [1](https://www.nature.com/articles/s41398-021-01367-x) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003599/1.0.0/dataset_description.json) |
| [Working memory in healthy and schizophrenic individuals](../dataset-cards/r-b9d5dcff4b026cc9.md) | component | component_only | 0 | Defaced anatomical images. The README names missing subject IDs. | [1](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000115/master/README) |
| [rsfMR comorbidity SmokingandSchizophrenia](../dataset-cards/r-f05ea2bd34e9d5eb.md) | brain MRI | partial | 2 | OpenNeuro accession confirms imaging type. Version counts still require reconciliation. | [1](https://openneuro.org/datasets/ds001461) [2](https://raw.githubusercontent.com/OpenNeuroDatasets/ds001461/1.0.3/dataset_description.json) |
| [IVDM3Seg](../dataset-cards/r-9ebd083fc3280f26.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MRNet](../dataset-cards/r-6aff6aa4dc3c8cbf.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [EMIDEC](../dataset-cards/r-ef9e292d740b5d8c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [iSeg2017](../dataset-cards/r-3ae4e1e6fbd97d82.md) | brain MRI | partial | 13 | Six-month infant cohort. | [1](https://iseg2017.web.unc.edu/) |
| [UW-Madison GI Tract Image Segmentation](../dataset-cards/r-b76b789ee029b02b.md) | excluded | excluded | 0 | Imported target outside brain MRI. |  |
| [MUDI2019](../dataset-cards/r-62dca8522006119d.md) | component | component_only | 0 | The later protocol describes 1344 volumes and five volunteers. The imported 2019 edition is unresolved. | [1](https://zenodo.org/records/3718990) [2](https://www.miccai2019.org/wp-content/uploads/2019/10/MICCAI-Programme-Book-for-web.pdf#page=91) |
| [iSeg-2019](../dataset-cards/r-ae6386751e297b7e.md) | brain MRI | partial | 13 | Six-month infant cohort. | [1](https://iseg2019.web.unc.edu/) |
| [Longitudinal Multiple Sclerosis Lesion Segmentation](../dataset-cards/r-c2c74f5cf7f8e3f9.md) | limited evidence | partial | 3 | Two expert raters outlined white matter lesions. | [1](https://pubmed.ncbi.nlm.nih.gov/28491937/) |
| [COSMOS 2022](../dataset-cards/r-6af7514ecc462435.md) | excluded | excluded | 0 | Carotid vessel wall target. | [1](https://vessel-wall-segmentation-2022.grand-challenge.org/vessel-wall-segmentation-2022/) |
| [cSeg-2022](../dataset-cards/r-89e25da7b35aff9f.md) | brain MRI | partial | 12 | Cross-time-point cerebellum challenge. | [1](https://tarheels.live/cseg2022/) |
| [Brain Tumor Progression Prediction](../dataset-cards/r-7a9fb981914f2b02.md) | brain MRI | partial | 9 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/brain-tumor-progression/) |
| [Heart Segmentation in MR Images](../dataset-cards/r-381f4160c1fc08ff.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [VWS 2021](../dataset-cards/r-9d0396870b66fe6c.md) | excluded | excluded | 0 | No brain target identified in the imported anatomy or indication. |  |
| [Atrial Segmentation Challenge](../dataset-cards/r-1dd7654164f05f17.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [IronTract Challenge 2019](../dataset-cards/r-78d98d2678b49af4.md) | excluded | excluded | 0 | Ex vivo macaque brains. | [1](https://pubmed.ncbi.nlm.nih.gov/35636227/) |
| [DiSCo 2021](../dataset-cards/r-ddb18bf232b1cea3.md) | excluded | excluded | 0 | Numerical connectivity phantom. | [1](https://pubmed.ncbi.nlm.nih.gov/34632021/) |
| [RealNoiseMR 2021](../dataset-cards/r-184ad65d75bb711e.md) | brain MRI | partial | 5 | Protocol describes planned motion degradation for testing robustness. | [1](https://realnoisemri.grand-challenge.org/) |
| [MOOD 2022-brain](../dataset-cards/r-bb30825ca4329935.md) | brain MRI | partial | 4 | Protocol proposes more than 600 scans per modality. Delivery and actual counts remain unresolved. | [1](https://zenodo.org/records/6362313) |
| [AAPM-RT-MAC](../dataset-cards/r-abd53472b965dcf9.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [HVSMR 2016](../dataset-cards/r-e3fb455325b0762d.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MRBrainS13](../dataset-cards/r-1b77cb8952b14905.md) | brain MRI | partial | 4 | Online segmentation evaluation in 3T MRI. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4680055/) |
| [HARDI Reconstruction Challenge Dataset](../dataset-cards/r-ea5b462c7be02b73.md) | component | component_only | 0 | Diffusion reconstruction benchmark. Clinical observation status unresolved. | [1](https://hardi.epfl.ch/static/events/2013_ISBI/) |
| [CAUSE07](../dataset-cards/r-d51a8261aba64800.md) | brain MRI | partial | 5 | Caudate segmentation challenge. | [1](https://cause07.grand-challenge.org/) |
| [ISMRM2015](../dataset-cards/r-312c9232c4432cca.md) | component | component_only | 0 | Simulated acquisition with 32 diffusion directions. No additional patient count. | [1](https://tractometer.org/ismrm2015/dwi_data) |
| [Where is VALDO?](../dataset-cards/r-e0fc220b1672f277.md) | limited evidence | partial | 2 | VALDO separates three vascular lesion targets. | [1](https://arxiv.org/abs/2208.07167) |
| [NEATBrainS15](../dataset-cards/r-1a7fa6d06e7406e9.md) | brain MRI | partial | 5 | Comparison of neonatal and adult segmentation tasks. | [1](https://www.isi.uu.nl/research/challenges/neatbrains/) |
| [MRBrainS18](../dataset-cards/r-d1b673d0d0e76733.md) | limited evidence | partial | 2 | The challenge describes revision and extension of MRBrainS13. | [1](https://mrbrains18.isi.uu.nl/index.html) |
| [STACOM 2011](../dataset-cards/r-7e77052cd331d94b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [3T Brain-Behavior MR](../dataset-cards/r-fdfcf8b1eb6de88e.md) | brain MRI | partial | 4 | Structural imaging and behavioural data. | [1](https://www.nitrc.org/projects/confrep2014) |
| [Connectivity Test-Retest MR](../dataset-cards/r-c2c1051367a37b8f.md) | brain MRI | partial | 5 | BNU-1 subset of C-BIRD with approximately six weeks between sessions. | [1](https://fcon_1000.projects.nitrc.org/indi/CoRR/html/bnu_1.html) |
| [Mindboggle-101](../dataset-cards/r-b07e854778dc7ff8.md) | brain MRI | partial | 9 | Includes 20 OASIS reliability subjects and five newly scanned participants. | [1](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2012.00171/full) |
| [Individual Brain Charting (IBC)](../dataset-cards/r-530be8944a4160da.md) | brain MRI | partial | 5 | High-resolution functional cognitive mapping. | [1](https://project.inria.fr/IBC/) |
| [Raider](../dataset-cards/r-9cc1433e14ddc44d.md) | brain MRI | partial | 5 | Naturalistic audiovisual stimulation in healthy adults. | [1](https://github.com/HaxbyLab/raiders_data) |
| [Diffusion MR Data Harmonisation](../dataset-cards/r-2a37a293a3fe879d.md) | component | component_only | 0 | Repeated acquisitions across three scanners. Challenge revision match remains open. | [1](https://pubmed.ncbi.nlm.nih.gov/30716459/) |
| [MEMENTO](../dataset-cards/r-e282c4ea945773a5.md) | brain MRI | partial | 5 | Predict held-out diffusion signals across encoding parameters. | [1](https://pubmed.ncbi.nlm.nih.gov/34237442/) |
| [MUDI2019](../dataset-cards/r-75c266ec852f1d9f.md) | component | component_only | 0 | The later protocol describes 1344 volumes and five volunteers. The imported 2019 edition is unresolved. | [1](https://zenodo.org/records/3718990) [2](https://www.miccai2019.org/wp-content/uploads/2019/10/MICCAI-Programme-Book-for-web.pdf#page=91) |
| [CMRxMotion](../dataset-cards/r-439a4eba793944d7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PDMR-BL0293-F563](../dataset-cards/r-72e40299169ccae7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PDMR-292921-168-R](../dataset-cards/r-109c007fd4a46ba9.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PDMR-997537-175-T](../dataset-cards/r-a536097a687762c3.md) | excluded | excluded | 0 | Imported target outside brain MRI. |  |
| [PDMR-425362-245-T](../dataset-cards/r-2bafd39c2f0c44e9.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [PDMR-521955-158-R4](../dataset-cards/r-33b65991a1368e4a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ICDC-Glioma](../dataset-cards/r-7149849160332715.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [Generation R Pediatric MR Resources](../dataset-cards/r-4deb3d61db133e51.md) | limited evidence | partial | 2 | Age-specific T1 template. A template is not a scan per child. | [1](https://www.nitrc.org/projects/genr) |
| [High-quality diffusion-weighted imaging of Parkinson](../dataset-cards/r-6a2d2a6dcdc9fee5.md) | brain MRI | partial | 7 | Matched controls are distinct from patients. | [1](https://www.nitrc.org/projects/parktdi) |
| [MGH Neonatal/Pediatric ADC Atlases](../dataset-cards/r-3eb2c8907b071bfc.md) | brain MRI | partial | 5 | Ten age groups. Derived atlases are not individual observations. | [1](https://www.nitrc.org/projects/mgh_adcatlases/) |
| [RIDER Phantom MR](../dataset-cards/r-56ba621912180734.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [RIDER Breast MR](../dataset-cards/r-c4cf32604b384dd0.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ATLAS2023](../dataset-cards/r-b8e8cadb8d798d95.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [SMILE-UHURA2023](../dataset-cards/r-c13fbc83916b1cea.md) | brain MRI | partial | 5 | Separate hidden 7T evaluation set. | [1](https://arxiv.org/abs/2411.09593) |
| [CMRxRecon](../dataset-cards/r-db256d4a2eb510f7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CAS2023](../dataset-cards/r-37412a8c01991b70.md) | brain MRI | partial | 10 | Challenge design targets patients with symptomatic intracranial stenosis. | [1](https://zenodo.org/records/7839970) |
| [CROWN2023](../dataset-cards/r-631302363fd4afa9.md) | component | component_only | 0 | A challenge submission classifies circle of Willis variants from TOF angiography. Other tasks unresolved. | [1](https://crown.isi.uu.nl/wp-content/uploads/2024/12/method_AIntropy_task1.pdf#page=1) |
| [QuantConn](../dataset-cards/r-66bb35ca2958bfc2.md) | brain MRI | partial | 6 | The challenge evaluates harmonisation of diffusion processing. | [1](https://pubmed.ncbi.nlm.nih.gov/39606717/) |
| [BONBID-HIE2023](../dataset-cards/r-8a346d177f5f4258.md) | limited evidence | partial | 2 | Challenge provides skull-stripped ADC maps. | [1](https://bonbid-hie2023.grand-challenge.org/data/) |
| [LLD-MMR2023](../dataset-cards/r-937b0a9f38500af6.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [WBMR-NF](../dataset-cards/r-e068f224f354ea28.md) | component | component_only | 0 | Whole-body MRI for neurofibromatosis. Brain coverage unresolved. | [1](https://mgh-3dqi.github.io/) |
| [SLCN](../dataset-cards/r-d17fef1cb19de300.md) | component | component_only | 0 | Neonatal imaging source identified. This is distinct from HCP Young Adult. | [1](https://slcn.grand-challenge.org/) |
| [SPPIN2023](../dataset-cards/r-7e0b814778641873.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Shifts Challenge 2022](../dataset-cards/r-3d42da86981facaa.md) | component | component_only | 0 | 3D MRI for multiple sclerosis lesion segmentation. The companion marine task is excluded. | [1](https://shifts.ai/challenges) |
| [Mouse-Astrocytoma](../dataset-cards/r-9206217af854590e.md) | excluded | excluded | 0 | Nonhuman or phantom data outside the clinical cohort. |  |
| [GBM-MR-NER-Outcomes](../dataset-cards/r-f02aefb5324e15c3.md) | brain MRI | partial | 7 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/analysis-result/gbm-mr-ner-outcomes/) |
| [UPENN-GBM](../dataset-cards/r-3180689183756e97.md) | brain MRI | partial | 8 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/upenn-gbm/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [ISPY1-Tumor-SEG-Radiomics](../dataset-cards/r-c87b1aa43278b041.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [I-SPY2 Trial](../dataset-cards/r-286a29af3d9bf636.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [IvyGAP-Radiomics](../dataset-cards/r-2402bde25f45bbf1.md) | brain MRI | partial | 13 | Preoperative MRI with segmentation labels and radiomic features. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/analysis-result/ivygap-radiomics/) |
| [Brain-TR-GammaKnife](../dataset-cards/r-b731f115f0059182.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/brain-tr-gammaknife/) |
| [ExACT](../dataset-cards/r-b50a72b3dbb7d183.md) | limited evidence | partial | 8 | The version 1 table includes 30 subjects. Verify anatomical coverage separately. | [1](https://www.cancerimagingarchive.net/collection/exact/) |
| [ACNS0332-Tumor-Annotations](../dataset-cards/r-8c52ac3fde12a5c1.md) | limited evidence | partial | 3 | Longitudinal paediatric tumour annotations. Removed files are not a reference count. | [1](https://www.cancerimagingarchive.net/analysis-result/acns0332-tumor-annotations/) |
| [UCSF-PDGM](../dataset-cards/r-2e03fb9192277705.md) | brain MRI | partial | 9 | Archive subjects across all listed components. MRI subset size may differ. | [1](https://www.cancerimagingarchive.net/collection/ucsf-pdgm/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [RHUH-GBM](../dataset-cards/r-b82dd40e6209d4ed.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/rhuh-gbm/) |
| [RIDER Neuro MR](../dataset-cards/r-8e74bb699fdc306d.md) | brain MRI | partial | 7 | Archive subjects across all listed components. MRI subset size may differ. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/collection/rider-neuro-mri/) |
| [Meningioma-SEG-CLASS](../dataset-cards/r-67545bd480fb4a89.md) | brain MRI | partial | 7 | Source-specific archive or analysis population. No cross-study deduplication. | [1](https://www.cancerimagingarchive.net/collection/meningioma-seg-class/) |
| [Mouse-Mammary](../dataset-cards/r-bbb499e8bedfa4bd.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MRQy-Quality-Measures](../dataset-cards/r-bc5547f8d773437b.md) | component | component_only | 0 | Quality metrics from TCGA-GBM and CPTAC-GBM. The 233-subject pool also includes cervical data. | [1](https://www.cancerimagingarchive.net/analysis-result/mrqy-quality-measures/) |
| [DICOM-Glioma-SEG](../dataset-cards/r-be3bea66e40757ba.md) | brain MRI | partial | 10 | The transformation restores patient orientation and resolution. Year uses the archive version 1 date. | [1](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) |
| [ADAM2020](../dataset-cards/r-8a3e76d9b614f1f8.md) | brain MRI | partial | 12 | Image pairs include structural MRI and TOF angiography. | [1](https://pubmed.ncbi.nlm.nih.gov/34052465/) |
| [CSI15](../dataset-cards/r-307db4beb615358a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [LPBA40](../dataset-cards/r-c8ef6efc138c055f.md) | brain MRI | partial | 5 | Registration evaluation with anatomical labels. | [1](https://continuousregistration.grand-challenge.org/data/) |
| [Continuous Registration ISBR18](../dataset-cards/r-2fb8fb960de88dd1.md) | brain MRI | partial | 5 | Registration evaluation with anatomical labels. | [1](https://continuousregistration.grand-challenge.org/data/) |
| [CUMC12](../dataset-cards/r-fedd9e3d6ad88bd1.md) | component | component_only | 0 | Challenge text reports 18 images despite the name. Do not infer a patient count from either number. | [1](https://continuousregistration.grand-challenge.org/data/) |
| [MGH10](../dataset-cards/r-c111ba9e41d24dc9.md) | brain MRI | partial | 5 | Registration evaluation with anatomical labels. | [1](https://continuousregistration.grand-challenge.org/data/) |
| [BrainPTM 2021](../dataset-cards/r-b10775e547b0c154.md) | brain MRI | partial | 4 | Presurgical white matter tract mapping. | [1](https://brainptm-2021.grand-challenge.org/) |
| [OpenMind](../dataset-cards/r-9c064673c852480a.md) | component | component_only | 0 | Self-supervised training pool drawn from 800 OpenNeuro datasets. Brain-only denominator unresolved. | [1](https://huggingface.co/datasets/AnonRes/OpenMind) |
| [COVID-19-NY-SBU](../dataset-cards/r-394e381474a2c33a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ACRIN-HNSCC-FDG-PET-CT (ACRIN 6685)](../dataset-cards/r-2d757c2b25c4806a.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [ACRIN-FMISO-Brain (ACRIN 6684)](../dataset-cards/r-6035e7139b596643.md) | component | component_only | 0 | An MRI component exists. PET view identity remains unresolved. | [1](https://www.cancerimagingarchive.net/collection/acrin-fmiso-brain/) |
| [AREN0532](../dataset-cards/r-cd3cec5451c2eb9c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0534](../dataset-cards/r-a1b4de780e456816.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AHOD0831](../dataset-cards/r-c7ee7033ac8e1999.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [HNSCC](../dataset-cards/r-e4d601e30a270289.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CC-Tumor Heterogeneity](../dataset-cards/r-6427ffeef3bce57c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-BLCA](../dataset-cards/r-958ca127756c8fab.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [TCGA-HNSC](../dataset-cards/r-8c06ea0160237e9b.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [TCGA-KIRP](../dataset-cards/r-3c9adf4288697be3.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-LIHC](../dataset-cards/r-32c933172111f8f1.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-PRAD](../dataset-cards/r-a821b16c4c86afa8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [TCGA-UCEC](../dataset-cards/r-3f3ebd2fc29327fb.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CPTAC-LUAD](../dataset-cards/r-0520faa636cbb6ea.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-PDA](../dataset-cards/r-1e07f92ff325135c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-SAR](../dataset-cards/r-a3839fd6b60e006c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-UCEC](../dataset-cards/r-bae9af2a8194a27e.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-CRC](../dataset-cards/r-905f9c59450109bf.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-GEC](../dataset-cards/r-52092998783fa4c8.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-MML](../dataset-cards/r-76f525c170609a04.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-PCA](../dataset-cards/r-38e8863f5ed9e587.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIN-Breast](../dataset-cards/r-32431dc5eaef6fce.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AHEP0731](../dataset-cards/r-0bfd0a510c5a10f2.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-edf3c44f416c270c.md) | excluded | excluded | 0 | No specific brain MRI component established in the imported indication. |  |
| [BREAST-DIAGNOSIS](../dataset-cards/r-3cfb744002240b13.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Parkinson](../dataset-cards/r-4800d2d8db1dbb97.md) | component | component_only | 0 | MRI procedure manual for Parkinson disease research. Imported phase uncertain. | [1](https://www.ppmi-info.org/sites/default/files/docs/PPMI_002_MRI_Imaging_Manual_Final_v1.0_20250122_Executed-1.pdf#page=6) |
| [QIDW](../dataset-cards/r-e1a0c79e239cab8c.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Soft-tissue-Sarcoma](../dataset-cards/r-b8925d557da6d1a9.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [Seg Soft Tissue](../dataset-cards/r-b824cb9041acc03d.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-568b077ac981df1a.md) | component | component_only | 0 | De-identification evaluation collection. Brain-specific composition unconfirmed. | [1](https://www.cancerimagingarchive.net/collection/pseudo-phi-dicom-data/) |
| [PDMR-833975-119-R](../dataset-cards/r-fdb38d31f434a80b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [ARAR0331](../dataset-cards/r-d407329c89bd263a.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [OASIS-3](../dataset-cards/r-55aa9279342d16bc.md) | component | component_only | 0 | PET inventory view of a multimodal programme. Exact subject intersection with MRI unresolved. | [1](https://sites.wustl.edu/oasisbrains/home/oasis-3/) |
| [TADPOLE](../dataset-cards/r-9d33c03e4783d1eb.md) | component | component_only | 0 | PET inventory view of a multimodal programme. Exact subject intersection with MRI unresolved. | [1](https://arxiv.org/pdf/1805.03909) |
| [ADNI](../dataset-cards/r-097714cde08d39fc.md) | component | component_only | 0 | PET inventory view of a multimodal programme. Exact subject intersection with MRI unresolved. | [1](https://adni.loni.usc.edu/about/) |
| [ADNIDOD](../dataset-cards/r-31df55f4bc11c546.md) | component | component_only | 0 | An analysis used MRI and PET for 89 subjects to study tau mismatch. The sample is not a full programme count. | [1](https://pubmed.ncbi.nlm.nih.gov/38552112/) |
| [AIBL](../dataset-cards/r-ada5ad9a3ed7beeb.md) | component | component_only | 0 | An MRI component exists. PET view identity remains unresolved. | [1](https://www.aibl.csiro.au/adni/index.html) |
| [PETfrog](../dataset-cards/r-f9eb7392a5eaff9f.md) | component | component_only | 0 | PETfrog is listed among sources for a brain MRI pool. File-level PET/MRI pairing remains unresolved. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| [AREN0532](../dataset-cards/r-5b486f2c2a6a299f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0533](../dataset-cards/r-6d2dc417cbc2ae15.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0533-Tumor-Annotations](../dataset-cards/r-e2b8a096b1c48337.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AREN0534](../dataset-cards/r-507ddf0dc86c739f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-PDA](../dataset-cards/r-1ae1ebc12cda026b.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-SAR](../dataset-cards/r-704135b7ac9e2642.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CPTAC-UCEC](../dataset-cards/r-f15203b3ac35329f.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-CRC](../dataset-cards/r-fbb7d88e92c2f7c5.md) | excluded | excluded | 0 | No brain target identified in the imported indication or anatomy. |  |
| [CMB-LCA](../dataset-cards/r-0d8a2af2113048b6.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [AHEP0731](../dataset-cards/r-7a2cf7c09b17d2f8.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [QIDW](../dataset-cards/r-9611bb4ee686588a.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CuRIOUS2018-MR FLAIR](../dataset-cards/r-7b8fc4232b32dd1b.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2018-US](../dataset-cards/r-1c0708d351e86c8a.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2018-MR T1W](../dataset-cards/r-35548ceaf83b0db6.md) | component | component_only | 0 | Preoperative MRI to intraoperative ultrasound registration with RESECT training and ten additional test cases. Imported channel membership unresolved. | [1](https://pubmed.ncbi.nlm.nih.gov/31425023/) |
| [CuRIOUS2019-MR-FLAIR](../dataset-cards/r-e4c33b365085856f.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019](../dataset-cards/r-215fcf923c0f0602.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019 US](../dataset-cards/r-1ee0def4eb1d47a1.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2019-MR T1W](../dataset-cards/r-d8724a34d9210ed9.md) | component | component_only | 0 | RESECT training set of 23 patients. Includes preoperative 3T contrast T1 and FLAIR. Do not sum channel views. | [1](https://curious2019.grand-challenge.org/Data/) |
| [CuRIOUS2022](../dataset-cards/r-a3050ef01cf0ddb7.md) | multiple modalities | partial | 7 | Shared coordinate frame. MRI and ultrasound category views must not be summed. | [1](https://curious2022.grand-challenge.org/data/) |
| [Learn2Reg LUMIR](../dataset-cards/r-779458bdda32a45d.md) | component | component_only | 0 | OpenBHB provides T1 scans for unlabelled registration. Resolve LUMIR versus the distinct ultrasound task before assigning a modality. | [1](https://learn2reg.grand-challenge.org/learn2reg-2024/) |
| [Prostate-MR-US-Biopsy](../dataset-cards/r-dce38389b6a88ff5.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [$$-RegPro2023](../dataset-cards/r-aed45860d9003975.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [STACOM 2011](../dataset-cards/r-5ac6d88fa2f4871f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [MitoEM](../dataset-cards/r-1ffb6b0390e5d7ae.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CADA](../dataset-cards/r-3ae4450854d44768.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CADA-AS](../dataset-cards/r-ea7e6927926c3956.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [CADA-RRE](../dataset-cards/r-d6e38cf6e855bee7.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [XPRESS2023](../dataset-cards/r-e438129205a3f103.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |
| [EndoVis23-PitVis](../dataset-cards/r-d335075043b2e87f.md) | excluded | excluded | 0 | Imported anatomy or modality outside the brain MRI review. |  |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [ACRIN-DSC-MR-Brain (ACRIN 6677)](https://www.cancerimagingarchive.net/collection/acrin-dsc-mr-brain/) | Archive total | subjects | 123 |
| [ACRIN-FMISO-Brain (ACRIN 6684)](https://www.cancerimagingarchive.net/collection/acrin-fmiso-brain/) | Archive total | subjects | 45 |
| [TCGA-GBM](https://www.cancerimagingarchive.net/collection/tcga-gbm/) | Archive total | subjects | 262 |
| [TCGA-LGG](https://www.cancerimagingarchive.net/collection/tcga-lgg/) | Archive total | subjects | 199 |
| [TCGA-LGG](https://www.cancerimagingarchive.net/collection/tcga-lgg/) | Imaging download, not volumes | archive images | 241183 |
| [CPTAC-GBM](https://www.cancerimagingarchive.net/collection/cptac-gbm/) | Archive total | subjects | 200 |
| [ACNS0332](https://www.cancerimagingarchive.net/collection/acns0332/) | Reported cohort | subjects | 85 |
| [GLIS-RT](https://www.cancerimagingarchive.net/collection/glis-rt/) | Archive total | subjects | 230 |
| [Vestibular-Schwannoma-SEG](https://www.cancerimagingarchive.net/collection/vestibular-schwannoma-seg/) | Archive total | subjects | 242 |
| [Vestibular-Schwannoma-SEG](https://www.cancerimagingarchive.net/collection/vestibular-schwannoma-seg/) | Imaging download, not volumes | archive images | 48582 |
| [Burdenko-GBM-Progression](https://www.cancerimagingarchive.net/collection/burdenko-gbm-progression/) | Archive total | subjects | 180 |
| [GammaKnife-Hippocampal](https://www.cancerimagingarchive.net/collection/gammaknife-hippocampal/) | Archive total | subjects | 390 |
| [Ivy Glioblastoma Atlas Project (IvyGAP)](https://www.cancerimagingarchive.net/collection/ivygap/) | Archive total | subjects | 39 |
| [CrossMoDA2021](https://arxiv.org/abs/2201.02831) | Annotated ceT1 training | scans | 105 |
| [CrossMoDA2021](https://arxiv.org/abs/2201.02831) | Unannotated hrT2 training | scans | 105 |
| [OASIS-1](https://pubmed.ncbi.nlm.nih.gov/17714011/) | Cross-sectional | participants | 416 |
| [OASIS-1](https://pubmed.ncbi.nlm.nih.gov/17714011/) | Clinical AD subgroup | participants | 100 |
| [OASIS-2](https://pubmed.ncbi.nlm.nih.gov/19929323/) | Longitudinal | participants | 150 |
| [OASIS-2](https://pubmed.ncbi.nlm.nih.gov/19929323/) | Longitudinal | sessions | 373 |
| [OASIS-3](https://sites.wustl.edu/oasisbrains/home/oasis-3/) | Site total | participants | 1378 |
| [OASIS-3](https://sites.wustl.edu/oasisbrains/home/oasis-3/) | MR only | sessions | 2842 |
| [OASIS-3](https://www.medrxiv.org/content/10.1101/2019.12.13.19014902v1.full.pdf#page=19) | 2019 CDR table | participants | 1098 |
| [OASIS-3](https://www.medrxiv.org/content/10.1101/2019.12.13.19014902v1.full.pdf#page=19) | 2019 preprint | MR sessions | 2168 |
| [OASIS-3](https://www.medrxiv.org/content/10.1101/2019.12.13.19014902v1.full.pdf#page=19) | 2019 QC-passing T1 | segmentations | 1912 |
| [QIN GBM Treatment Response](https://www.cancerimagingarchive.net/collection/qin-gbm-treatment-response/) | Archive total | subjects | 54 |
| [QIN-BRAIN-DSC-MR](https://www.cancerimagingarchive.net/collection/qin-brain-dsc-mri/) | Archive total | subjects | 49 |
| [TADPOLE](https://arxiv.org/pdf/1805.03909) | Protocol D1 | participants | 1667 |
| [TADPOLE](https://arxiv.org/pdf/1805.03909) | D2 historical | participants | 896 |
| [TADPOLE](https://arxiv.org/pdf/1805.03909) | D3 cross-sectional | participants | 896 |
| [MSSEG-2](https://pubmed.ncbi.nlm.nih.gov/42168373/) | Study | FLAIR pairs | 100 |
| [ISLES 2022](https://www.nature.com/articles/s41597-022-01875-5) | ISLES 2022 | cases | 400 |
| [WMH](https://pubmed.ncbi.nlm.nih.gov/30908194/) | Training | image sets | 60 |
| [WMH](https://pubmed.ncbi.nlm.nih.gov/30908194/) | Test | image sets | 110 |
| [BraTS 2019](https://arxiv.org/pdf/2112.10074#page=9) | QU-BraTS training experiment | examples | 335 |
| [BraTS 2020](https://arxiv.org/pdf/2112.10074#page=9) | QU-BraTS 2020 description | patients | 369 |
| [MSD01 BrainTumour](https://arxiv.org/pdf/2106.05735) | MSD brain | multiparametric examples | 750 |
| [MSD04 Hippocampus](https://arxiv.org/pdf/2106.05735) | Training | volumes | 263 |
| [MSD04 Hippocampus](https://arxiv.org/pdf/2106.05735) | Test | volumes | 131 |
| [fastMR](https://arxiv.org/abs/2012.06318) | 2020 challenge | brain scans | 7299 |
| [fastMR](https://arxiv.org/abs/2012.06318) | Held-out evaluation | scans | 894 |
| [AOMIC-ID1000](https://www.nature.com/articles/s41597-021-00870-6) | ID1000 | participants | 928 |
| [Brain Segmentation Testing Protocol](https://www.nitrc.org/projects/bstp/) | Protocol | MRI datasets | 312 |
| [Human Connectome Project (HCP)](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) | S1200 | participants | 1206 |
| [Human Connectome Project (HCP)](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) | Structural MRI | participants | 1113 |
| [Human Connectome Project (HCP)](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) | 7T MRI | participants | 184 |
| [Human Connectome Project (HCP)](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) | 3T retest | participants | 46 |
| [LGG-1p19qDeletion](https://www.cancerimagingarchive.net/collection/lgg-1p19qdeletion/) | Reported cohort | subjects | 159 |
| [Lausanne TOF-MRA Aneurysm Cohort](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003949/master/README) | Total | participants | 284 |
| [Lausanne TOF-MRA Aneurysm Cohort](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003949/master/README) | Healthy | controls | 127 |
| [MASiVar](https://pubmed.ncbi.nlm.nih.gov/34270123/) | Study | scans | 319 |
| [MASiVar](https://pubmed.ncbi.nlm.nih.gov/34270123/) | Study | adults | 14 |
| [MASiVar](https://pubmed.ncbi.nlm.nih.gov/34270123/) | Study | children | 83 |
| [MIRIAD dataset](https://pubmed.ncbi.nlm.nih.gov/26275383/) | Challenge | participants | 69 |
| [MIRIAD dataset](https://pubmed.ncbi.nlm.nih.gov/26275383/) | Challenge | controls | 23 |
| [MIRIAD dataset](https://pubmed.ncbi.nlm.nih.gov/26275383/) | Repeated acquisitions | image sets | 708 |
| [MPI-Leipzig Mind-Brain-Body](https://pubmed.ncbi.nlm.nih.gov/30747911/) | Publication cohort | participants | 227 |
| [MPI-Leipzig Mind-Brain-Body](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000221/master/README) | Repository README | participants | 318 |
| [Multi-echo Cambridge](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000258/master/README) | Repository README | subject datasets | 89 |
| [NARPS](https://www.nature.com/articles/s41597-019-0113-7) | Task | participants | 108 |
| [Naturalistic Neuroimaging Database](https://www.nature.com/articles/s41597-020-00680-2) | Study | participants | 86 |
| [REMBRANDT](https://www.cancerimagingarchive.net/collection/rembrandt/) | Archive total | subjects | 130 |
| [SIMON Dataset](https://doi.org/10.15387/fcp_indi.retro.simon) | All sites | volunteer | 1 |
| [SIMON Dataset](https://doi.org/10.15387/fcp_indi.retro.simon) | All sites | sessions | 73 |
| [T1 Chronotype Sleep Study](https://raw.githubusercontent.com/OpenNeuroDatasets/ds003826/master/README) | Repository README | participants | 136 |
| [TCGA-GBM-QI-Radiogenomics](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-qi-radiogenomics/) | Reported cohort | subjects | 55 |
| [TCGA-GBM-Radiogenomics](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-radiogenomics/) | Archive | subjects | 75 |
| [BraTS-TCGA-GBM](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) | Archive total | subjects | 135 |
| [BraTS-TCGA-LGG](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) | Archive total | subjects | 108 |
| [TCGA-LGG-Mask](https://www.cancerimagingarchive.net/analysis-result/tcga-lgg-mask/) | Reported cohort | subjects | 108 |
| [TCGA-LGG-Mask](https://www.cancerimagingarchive.net/analysis-result/tcga-lgg-mask/) | Four contrasts | ROI masks | 406 |
| [Washington University 120](https://raw.githubusercontent.com/OpenNeuroDatasets/ds000243/master/README) | Repository README | MRI datasets | 120 |
| [MUDI2019](https://zenodo.org/records/3718990) | Later protocol | volumes | 1344 |
| [MUDI2019](https://zenodo.org/records/3718990) | Later protocol | volunteers | 5 |
| [Longitudinal Multiple Sclerosis Lesion Segmentation](https://pubmed.ncbi.nlm.nih.gov/28491937/) | Annotated | datasets | 82 |
| [Brain Tumor Progression Prediction](https://www.cancerimagingarchive.net/collection/brain-tumor-progression/) | Archive total | subjects | 20 |
| [Connectivity Test-Retest MR](https://fcon_1000.projects.nitrc.org/indi/CoRR/html/bnu_1.html) | Test-retest | volunteers | 57 |
| [Individual Brain Charting (IBC)](https://project.inria.fr/IBC/) | Cognitive mapping | brains | 12 |
| [MUDI2019](https://zenodo.org/records/3718990) | Later protocol | volumes | 1344 |
| [MUDI2019](https://zenodo.org/records/3718990) | Later protocol | volunteers | 5 |
| [Generation R Pediatric MR Resources](https://www.nitrc.org/projects/genr) | Template contributors | children | 130 |
| [High-quality diffusion-weighted imaging of Parkinson](https://www.nitrc.org/projects/parktdi) | Study | subjects | 53 |
| [High-quality diffusion-weighted imaging of Parkinson](https://www.nitrc.org/projects/parktdi) | Matched | controls | 26 |
| [GBM-MR-NER-Outcomes](https://www.cancerimagingarchive.net/analysis-result/gbm-mr-ner-outcomes/) | Reported cohort | subjects | 45 |
| [UPENN-GBM](https://www.cancerimagingarchive.net/collection/upenn-gbm/) | Archive total | subjects | 630 |
| [UPENN-GBM](https://www.cancerimagingarchive.net/collection/upenn-gbm/) | Imaging download, not volumes | archive images | 828234 |
| [IvyGAP-Radiomics](https://www.cancerimagingarchive.net/analysis-result/ivygap-radiomics/) | Archive total | subjects | 37 |
| [Brain-TR-GammaKnife](https://www.cancerimagingarchive.net/collection/brain-tr-gammaknife/) | Archive total | subjects | 47 |
| [ExACT](https://www.cancerimagingarchive.net/collection/exact/) | Version 1 | subjects | 30 |
| [UCSF-PDGM](https://www.cancerimagingarchive.net/collection/ucsf-pdgm/) | Archive total | subjects | 495 |
| [UCSF-PDGM](https://www.cancerimagingarchive.net/collection/ucsf-pdgm/) | Imaging download, not volumes | archive images | 12030 |
| [RHUH-GBM](https://www.cancerimagingarchive.net/collection/rhuh-gbm/) | Archive total | subjects | 40 |
| [RHUH-GBM](https://www.cancerimagingarchive.net/collection/rhuh-gbm/) | Imaging download, not volumes | archive images | 720 |
| [RIDER Neuro MR](https://www.cancerimagingarchive.net/collection/rider-neuro-mri/) | Archive total | subjects | 19 |
| [Meningioma-SEG-CLASS](https://www.cancerimagingarchive.net/collection/meningioma-seg-class/) | Reported cohort | subjects | 96 |
| [DICOM-Glioma-SEG](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) | Reported cohort | subjects | 167 |
| [ADAM2020](https://pubmed.ncbi.nlm.nih.gov/34052465/) | Training | cases | 113 |
| [ADAM2020](https://pubmed.ncbi.nlm.nih.gov/34052465/) | Training | aneurysms | 129 |
| [ADAM2020](https://pubmed.ncbi.nlm.nih.gov/34052465/) | Test | cases | 141 |
| [ADAM2020](https://pubmed.ncbi.nlm.nih.gov/34052465/) | Test | aneurysms | 153 |
| [LPBA40](https://continuousregistration.grand-challenge.org/data/) | LPBA40 | structures | 56 |
| [LPBA40](https://continuousregistration.grand-challenge.org/data/) | LPBA40 | volunteers | 40 |
| [Continuous Registration ISBR18](https://continuousregistration.grand-challenge.org/data/) | ISBR18 | structures | 84 |
| [Continuous Registration ISBR18](https://continuousregistration.grand-challenge.org/data/) | ISBR18 | images | 18 |
| [CUMC12](https://continuousregistration.grand-challenge.org/data/) | Challenge description | images | 18 |
| [MGH10](https://continuousregistration.grand-challenge.org/data/) | MGH10 | structures | 74 |
| [MGH10](https://continuousregistration.grand-challenge.org/data/) | MGH10 | subjects | 10 |

## Outstanding release identities

| Imported record | Reason |
|---|---|
| Brain-MRI | Tianchi listing lacks accessible source metadata for this review. |
| Br35H | Author notebook located. Identity of the imported mirror remains unresolved. |
| Serum Grey Matter Cortical Thickness | Accession ds002380 needs primary evidence. Third-party indexes are insufficient. |

## Subsequent research uses

| Resource | Reported use |
|---|---|
| TCGA-GBM | [BraTS-TCGA-GBM — Preoperative GBM selection with expert-corrected labels and radiomics.](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) |
| TCGA-GBM | [TCGA-GBM-QI-Radiogenomics — The archive identifies the parent collection. Exact overlap remains unresolved.](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-qi-radiogenomics/) |
| TCGA-GBM | [GBM-MR-NER-Outcomes — The archive identifies the parent collection. Exact overlap remains unresolved.](https://www.cancerimagingarchive.net/analysis-result/gbm-mr-ner-outcomes/) |
| TCGA-GBM | [TCGA-GBM-Radiogenomics — Radiologist imaging assessments on TCGA-GBM.](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-radiogenomics/) |
| TCGA-LGG | [BraTS-TCGA-LGG — Preoperative LGG selection with expert-corrected labels and radiomics.](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) |
| TCGA-LGG | [TCGA-LGG-Mask — The archive identifies the parent collection. Exact overlap remains unresolved.](https://www.cancerimagingarchive.net/analysis-result/tcga-lgg-mask/) |
| ACNS0332 | [ACNS0332-Tumor-Annotations — The archive identifies the parent collection. Exact overlap remains unresolved.](https://www.cancerimagingarchive.net/analysis-result/acns0332-tumor-annotations/) |
| Ivy Glioblastoma Atlas Project (IvyGAP) | [IvyGAP-Radiomics — Paired labels and radiomic features from selected preoperative scans.](https://www.cancerimagingarchive.net/analysis-result/ivygap-radiomics/) |
| OASIS-1 | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| OASIS-1 | [Mindboggle-101 — The authors identify 20 OASIS reliability subjects among several sources.](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2012.00171/full) |
| OASIS-1 | [Learn2Reg OASIS — Cross-sectional MRI is paired for registration with corrected regional labels.](https://arxiv.org/pdf/2112.04489) |
| OASIS-2 | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| OASIS-3 | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| BraTS 2012 | [BraTS 2020 — The organisers document reuse of expert-labelled 2012 and 2013 data in the later series. The intersection is unquantified.](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| BraTS 2016 | [MSD01 BrainTumour — The authors report a subset of the 2016 and 2017 challenge data.](https://arxiv.org/pdf/2106.05735) |
| BraTS 2017 | [MSD01 BrainTumour — The Decathlon draws on 2016 and 2017 data, without a case map.](https://arxiv.org/pdf/2106.05735) |
| BraTS 2019 | [Uncertainty evaluation](https://arxiv.org/pdf/2112.10074#page=9) |
| BraTS 2020 | [Uncertainty evaluation](https://arxiv.org/pdf/2112.10074#page=9) |
| BraTS 2023 | [The pool lists HCP S1200 and BraTS 2023. Track coverage is unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| MSD04 Hippocampus | [Learn2Reg Hippocampus MR — The registration paper explicitly identifies prior Decathlon use. Publication dates differ from task dates.](https://arxiv.org/pdf/2112.04489) |
| ADNI | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| ADNI | [TADPOLE — ADNI histories support forecasts evaluated against newly observed visits.](https://arxiv.org/abs/2001.09016) |
| AOMIC-ID1000 | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| Human Connectome Project (HCP) | [S1200 group-average analyses.](https://hcp-db.humanconnectome.org/study/hcp-young-adult/document/extensively-processed-fmri-data-documentation) |
| IXI Dataset | [IXITiny pairs 566 T1 images with brain segmentations.](https://docs.torchio.org/latest/datasets/) |
| MIRIAD dataset | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| BraTS-TCGA-GBM | [BraTS 2020 — Preoperative GBM cases included. Exact label file identity unresolved.](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| BraTS-TCGA-GBM | [DICOM-Glioma-SEG — The archive identifies both preoperative analysis sets as sources of the DICOM conversions.](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) |
| BraTS-TCGA-LGG | [BraTS 2020 — Preoperative LGG cases included. Exact label file identity unresolved.](https://www.med.upenn.edu/cbica/brats2020/data.html) |
| BraTS-TCGA-LGG | [DICOM-Glioma-SEG — The archive identifies both preoperative analysis sets as sources of the DICOM conversions.](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) |
| MRBrainS13 | [MRBrainS18 — The archive identifies the parent collection. Exact overlap remains unresolved.](https://mrbrains18.isi.uu.nl/index.html) |
| MRBrainS13 | [NEATBrainS15 — NEATBrainS used the earlier adult segmentation challenge.](https://www.isi.uu.nl/research/challenges/neatbrains/) |
| UPENN-GBM | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
| UCSF-PDGM | [The study lists this resource in its MRI pool. Individual scan roles are unresolved.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) |
