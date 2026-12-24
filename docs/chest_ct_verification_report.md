# Chest CT verification audit

[Evolution](chest_ct_evolution.md) · [Field evidence](../data/exports/chest_ct_verified.jsonl) · [Changes](../data/exports/chest_ct_corrections.csv) · [Lineage](../data/exports/chest_ct_lineage.jsonl) · [Statistics](../analysis/chest_ct/statistics.json)

Screened 376 imported JSON rows representing 357 release records. README copies are excluded from the denominator. Both CT categories were screened in full. Cross-category title, link and anatomy screening includes PET, pathology and radiographic views, nonclinical controls and unresolved candidates.

**63 partial reviews, 61 component-only records, 81 unresolved, 152 excluded, 0 fully verified.** A partial review establishes individual fields only. 63 records have 218 changed field comparisons including terminology normalization, missing values and exclusions. 13 releases have 27 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/chest_ct_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. CT, CT angiography, time-resolved acquisitions and hybrid PET/CT have distinct sample units. Collection totals include all modalities unless scoped. TCIA release years refer to the archived version 1 update. File licences apply to the described payload. No user-level, patient-level or image-level deduplication across archives is inferred. Unresolved imported links are leads only. The graph uses one anchor for repeated trial views.Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| 3D CT Datasets | 261 |
| CT Datasets | 36 |
| X-ray Datasets | 24 |
| 3D PET Datasets | 20 |
| Histopathology | 10 |
| PET | 5 |
| Ultrasound | 4 |
| MRI Datasets | 4 |
| 3D Ultrasound Datasets | 4 |
| Fundus Photography | 2 |
| OCT | 1 |
| Dermoscopy | 1 |
| Microscopy | 1 |
| 3D MR Datasets | 1 |
| Video Datasets | 1 |
| 3D Other Datasets | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 9 |
| release_year | 23 |
| medical_specialty | 63 |
| anatomical_region | 63 |
| disease | 46 |
| imaging_modality | 63 |
| number_of_patients | 28 |
| number_of_images | 0 |
| number_of_volumes | 11 |
| number_of_frames | 0 |
| number_of_videos | 0 |
| input_structure | 63 |
| output_structure | 63 |
| annotation_type | 63 |
| annotation_granularity | 63 |
| original_tasks | 63 |
| original_data_source | 11 |
| subsequent_tasks | 0 |
| access_type | 21 |
| licence | 21 |
| dataset_name | 22 |
| representation | 0 |
| supervision | 0 |
| target_capabilities | 0 |
| sample_representation | 0 |
| number_of_qa_pairs | 0 |
| number_of_annotators | 1 |
| official_split | 0 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) | mixed collection | component_only | 0 | LIDC crops, binary malignancy rating groups. The imported task or edition may differ. | [1](https://www.nature.com/articles/s41597-022-01721-8) |
| [LoDoPaB-CT](../dataset-cards/r-99cdef724c252d70.md) | specialized CT | partial | 11 | Simulated measurements based on clinical LIDC-IDRI data. | [1](https://www.nature.com/articles/s41597-021-00893-z) |
| [5K+ CT Images on Fractured Limbs](../dataset-cards/r-bd48fc063ed5acdd.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [AREN0534](../dataset-cards/r-d20aaa8a77c846fb.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CT Medical Images](../dataset-cards/r-f34efaccf2c980c2.md) | review queue | unresolved | 0 | Resource identified, but the inspected listing does not establish the exact CT subset, labels or release agreement. | [1](https://www.kaggle.com/kmader/siim-medical-images/home) |
| [National Lung Screening Trial](../dataset-cards/r-afa77b7c4bf75464.md) | specialized CT | partial | 15 | TCIA CT subset. Both imported views describe NLST. Count the CT cohort once. Access to clinical data can differ. | [1](https://www.cancerimagingarchive.net/collection/nlst/) [2](https://pubmed.ncbi.nlm.nih.gov/21714641/) |
| [RSNA Intracranial Hemorrhage Detection](../dataset-cards/r-db1ba9faf4d3cd1e.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CT diagnosis of COVID-19](../dataset-cards/r-e0333e0869de0ca5.md) | thoracic CT | partial | 9 | Image classification | [1](https://covid-ct.grand-challenge.org/) |
| [COVID-19-CT SCAN IMAGES](../dataset-cards/r-7faef6782fbf8ea3.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [COVID_CT_COVID-CT](../dataset-cards/r-b9034c7a90151142.md) | thoracic CT | partial | 10 | Paper version only. Mirror membership is unconfirmed. | [1](https://arxiv.org/abs/2003.13865) |
| [Chest CT-Scan images Dataset](../dataset-cards/r-87c483768385699a.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [Cranium Image Dataset](../dataset-cards/r-7581588e800ea91c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SARS-COV-2 Ct-Scan Dataset](../dataset-cards/r-386fcc33e6d39bf3.md) | thoracic CT | partial | 10 | COVID-19 classification | [1](https://www.medrxiv.org/content/10.1101/2020.04.24.20078584v3) |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | mixed collection | component_only | 0 | LIDC crops, binary malignancy rating groups. The imported task or edition may differ. | [1](https://www.nature.com/articles/s41597-022-01721-8) |
| [The Visible Human Project](../dataset-cards/r-2c9f7a9b14af0301.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [RadImageNet (Subset: CT)](../dataset-cards/r-abe4a01d37dc2021.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. | [1](https://www.radimagenet.com/) |
| [Brain CT Images with ICH Masks](../dataset-cards/r-785d5b32e224b3bf.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CMB-CRC](../dataset-cards/r-4bd021462dd58f28.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-GEC](../dataset-cards/r-af79519cc860fb3b.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-MML](../dataset-cards/r-b4a7eed192755573.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-PCA](../dataset-cards/r-e3d4ba085a4bda58.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CPTAC-LSCC_CT_PET](../dataset-cards/r-fcf818872593857b.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [Finding and Measuring Lungs in CT Data](../dataset-cards/r-dabdc1ebc081c34c.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [Head CT Image Data](../dataset-cards/r-36e4464d1f6e9445.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [LDCTIQAC2023](../dataset-cards/r-0a76dcf008e2a501.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [APOLLO-5](../dataset-cards/r-730708513544dd78.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-057c487810ce7aec.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [CMB-LCA](../dataset-cards/r-15aa74b94a2a0db9.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [RIDER Phantom PET-CT](../dataset-cards/r-0c81dabfb1e4b733.md) | excluded | excluded | 0 | Phantom control, no clinical cohort inferred. |  |
| [AHOD0831](../dataset-cards/r-a8a4010dc5e48328.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Prostate-MRI](../dataset-cards/r-195938c1d3c3e000.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [AREN0532](../dataset-cards/r-349e13f8c8cdc005.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ImageCLEF 2016 (Duplicate)](../dataset-cards/r-ee13fa1cbc9fd28d.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [QUBIQ2020](../dataset-cards/r-67919da98c8e0cde.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [QUBIQ2021_2D_CT](../dataset-cards/r-ce7d1f57ab105fbf.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [Chest X-ray](../dataset-cards/r-df729c8b50341745.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [NIH Chest X-ray 14](../dataset-cards/r-1bee3311faaca48b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [COVIDx CXR-2](../dataset-cards/r-2e9aa495475ee6a5.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pneumothorax Masks X-Ray](../dataset-cards/r-0011e4c825fa8db3.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Chest XR COVID-19](../dataset-cards/r-fefbdd1d913f8206.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [COVID-19-Image](../dataset-cards/r-e8f2c6c281d2d46e.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Chest X-ray PA Dataset](../dataset-cards/r-2ab7f7bba0b9658c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Covid-19 Image Dataset](../dataset-cards/r-86ca53b46a1353e0.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pulmonary Chest X-Ray (ChinaSet)](../dataset-cards/r-606c3d02c24d17ed.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SIIM-ACR Pneumothorax Seg](../dataset-cards/r-f25f0e130c945a51.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) | mixed collection | component_only | 0 | LIDC crops, binary malignancy rating groups. The imported task or edition may differ. | [1](https://www.nature.com/articles/s41597-022-01721-8) |
| [RSNA Pneumonia Detection](../dataset-cards/r-5d962faa93ba864f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [VinBigData Chest X-ray](../dataset-cards/r-d0490ad6d3932e6f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SIIM-FISABIO-RSNA COVID-19](../dataset-cards/r-a545624ed40a05b4.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [COVIDGR](../dataset-cards/r-d67aa9898a9fd357.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ChestX-Det](../dataset-cards/r-259bd33b08cabbe0.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Synthetic COVID-19 CXR](../dataset-cards/r-a4bb476fc9246db7.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MIDRC-RICORD-1c](../dataset-cards/r-e0b0ac20e2d0fa0c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Chest X-ray Imaging](../dataset-cards/r-92407a6812863e09.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [COVID-19 Chest X-ray DB](../dataset-cards/r-ef4624f72c9f17ce.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pulmonary Chest X-Ray Seg](../dataset-cards/r-c712cef6bf196ff4.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CoronARe](../dataset-cards/r-56b883b4e409fd57.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Cardiac Atrial Images](../dataset-cards/r-29e4b1abbb8d404f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CMB-LCA](../dataset-cards/r-42fded8d1bcb7458.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [RadImageNet (Subset: MR)](../dataset-cards/r-a01c1f8b7cc339c0.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACDC-LungHP](../dataset-cards/r-683b0095675520a4.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [WSSS4LUAD](../dataset-cards/r-5c9891db22bc42b5.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Lung and Colon Histopathology](../dataset-cards/r-77dcbced177eae83.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-b8076fd8fd4ce949.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [CMB-LCA](../dataset-cards/r-c334e71e65bb40f7.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [RadImageNet (Subset: US)](../dataset-cards/r-9717cd8e0f96c60f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Tuberculosis Image](../dataset-cards/r-d40e8870ccd8929a.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CPTAC-LSCC_CT_PET](../dataset-cards/r-b1616aba1ad04993.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [TotalSegmentator](../dataset-cards/r-6b292a5d2dc36e8d.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. | [1](https://totalsegmentator.com/) |
| [AutoPET](../dataset-cards/r-a3cacf203dc6d7b9.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AutoPET II](../dataset-cards/r-b10ff5178a534a31.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ULS23](../dataset-cards/r-e5cd5b47690d0f89.md) | mixed collection | component_only | 0 | Universal lesion segmentation includes both anatomical regions. | [1](https://uls23.grand-challenge.org/evaluation-procedure/) |
| [DeepLesion](../dataset-cards/r-bd39d3adf1204f8d.md) | mixed collection | component_only | 0 | Lung nodules and other thoracic lesions occur among many sites. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052252/) |
| [CT-ORG](../dataset-cards/r-d7d4ddf2002ff168.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/ct-org/) |
| [SegTHOR](../dataset-cards/r-60105cd9528d2c64.md) | thoracic CT | partial | 10 | Organs at risk segmentation | [1](https://arxiv.org/abs/1912.05950) |
| [AbdomenAtlas](../dataset-cards/r-b5f5bdc092e283a5.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CT-RATE](../dataset-cards/r-b98240912f889a48.md) | thoracic CT | partial | 13 | The reconstruction-expanded inventory is larger than the source volume count. | [1](https://huggingface.co/datasets/ibrahimhamamci/CT-RATE) [2](https://www.nature.com/articles/s41551-025-01599-y) |
| [M3D](../dataset-cards/r-5d79201f59ea149e.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. | [1](https://github.com/BAAI-DCAI/M3D) |
| [AMOS22](../dataset-cards/r-ef8eca9ffb5a4bed.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [AMOS-MM](../dataset-cards/r-b7a00151d932b583.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [FLARE21](../dataset-cards/r-52a42cd843f3c584.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [FLARE22](../dataset-cards/r-6d500f4558304150.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [FLARE23](../dataset-cards/r-db76f69c2c6a55ce.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [WORD](../dataset-cards/r-60777b866ace05e7.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [RAOS](../dataset-cards/r-20822f2ed9f03764.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SLIVER07](../dataset-cards/r-c6cbe037bd6a787b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [LiTS](../dataset-cards/r-3cd268e9762c791b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pancreas-CT](../dataset-cards/r-1da80a4b0c3ec020.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CHAOS CT](../dataset-cards/r-d7fee76dbd7c5f42.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CHAOS MRI](../dataset-cards/r-282f0ace85b9372b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [KiTS19](../dataset-cards/r-1515c2195ec2c03b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [KiTS21](../dataset-cards/r-59fa5fa3abf1cb2f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [KiTS23](../dataset-cards/r-763546dd3733edab.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [KiPA22](../dataset-cards/r-887105efbf0ae4c8.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [AbdomenCT-1K](../dataset-cards/r-f42afee4a8243029.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MSD03-Liver](../dataset-cards/r-b1390c95a282393b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MSD06-Lung](../dataset-cards/r-219cbc57314c6bc7.md) | thoracic CT | partial | 12 | Tumour segmentation | [1](https://www.nature.com/articles/s41467-022-30695-9) |
| [MSD07-Pancreas](../dataset-cards/r-a3f65060c57e1860.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MSD08-HepaticVessel](../dataset-cards/r-eabf170b18932411.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MSD09-Spleen](../dataset-cards/r-e020c88026b4f715.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MSD10-Colon](../dataset-cards/r-9c830a93834f354b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [EXACT09](../dataset-cards/r-f37d3a0826ce36c9.md) | thoracic CT | partial | 9 | Airway extraction | [1](https://image.diku.dk/exact/information.php) |
| [LOLA11](../dataset-cards/r-b8a76611beda89e3.md) | thoracic CT | partial | 9 | Lung segmentation · Lobe segmentation | [1](https://lola11.grand-challenge.org/Details/) |
| [LUNA16](../dataset-cards/r-aa8a2bf4eadd8659.md) | thoracic CT | partial | 16 | Challenge standard requires at least three of four readers. A missed candidate cannot be recovered by candidate classification. | [1](https://luna16.grand-challenge.org/Data/) [2](https://zenodo.org/records/3723295) [3](https://pubmed.ncbi.nlm.nih.gov/28732268/) [4](https://luna16.grand-challenge.org/program/) |
| [ATM'22](../dataset-cards/r-faaeb3230649814f.md) | thoracic CT | partial | 10 | Airway segmentation | [1](https://arxiv.org/abs/2303.05745) |
| [AIIB23](../dataset-cards/r-dd7548803f646b5d.md) | thoracic CT | partial | 9 | Airway segmentation · Mortality prediction | [1](https://arxiv.org/abs/2506.11677) |
| [BIMCV COVID-19+](../dataset-cards/r-53266cf66bba7b0c.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://bimcv.cipf.es/bimcv-projects/bimcv-covid19/) |
| [COVID-19-AR](../dataset-cards/r-f4cc892abbdae0c5.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/covid-19-ar/) |
| [CT Images in COVID-19](../dataset-cards/r-3da189c62ae6b621.md) | thoracic CT | partial | 13 | Disease course analysis | [1](https://www.cancerimagingarchive.net/collection/ct-images-in-covid-19/) |
| [Chest CT Scans with COVID-19](../dataset-cards/r-b27f1fce06641862.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [MIDRC-RICORD-1a](../dataset-cards/r-353c34ed8c9c6a91.md) | thoracic CT | partial | 13 | Lesion segmentation · Diagnosis | [1](https://www.cancerimagingarchive.net/collection/midrc-ricord-1a/) |
| [COVID-19-20 Lung CT Lesion Segmentation Challenge](../dataset-cards/r-006efcb409431999.md) | thoracic CT | partial | 10 | Lesion segmentation | [1](https://covid-segmentation.grand-challenge.org/COVID-19-20/) |
| [COVID-19-NY-SBU](../dataset-cards/r-cd14f5102f5d741d.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=89096912&src=contextnavchildmode) |
| [COVID19-CT-1000](../dataset-cards/r-066a5688cdb34d0c.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [MIDRC-RICORD-1B](../dataset-cards/r-51aaf51ad38d91bf.md) | thoracic CT | partial | 15 | Negative controls. The publication describes scans, the archive counts subjects. | [1](https://www.cancerimagingarchive.net/collection/midrc-ricord-1b/) |
| [STOIC2021](../dataset-cards/r-68cb56e8e37690d7.md) | thoracic CT | partial | 11 | COVID-19 classification | [1](https://stoic2021.grand-challenge.org/stoic-db/) |
| [COVID-19 CT scans](../dataset-cards/r-86e249431fb99a72.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [COV19-CT-DB](../dataset-cards/r-e427311cdd12b72b.md) | thoracic CT | partial | 9 | Second competition. Severity annotations cover a subset. | [1](https://mlearn.lincoln.ac.uk/eccv-2022-ai-mia/) |
| [LNQ2023](../dataset-cards/r-0c7957e51046899e.md) | thoracic CT | partial | 9 | Lymph node segmentation | [1](https://lnqproject.org/datasets/) |
| [Parse2022](../dataset-cards/r-f411dc72dbc9feb5.md) | thoracic CT | partial | 8 | Pulmonary artery segmentation | [1](https://parse2022.grand-challenge.org/) |
| [LNDb](../dataset-cards/r-414bc10a7bb29c47.md) | thoracic CT | partial | 11 | Nodule detection | [1](https://lndb.grand-challenge.org/Data/) |
| [FUMPE](../dataset-cards/r-f1c9d976761ee838.md) | specialized CT | partial | 11 | Embolism detection | [1](https://www.nature.com/articles/sdata2018180) |
| [InSTANCE2022](../dataset-cards/r-d72d68f9ce1c3d67.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ISLES 2024](../dataset-cards/r-5c8c4347796b47c7.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [HaN-Seg](../dataset-cards/r-ebae820a7a185ce0.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SegRap2023](../dataset-cards/r-e4ae5ebf311540e0.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [PDDCA](../dataset-cards/r-8f814eb935b6a20a.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [StructSeg2019 Task 1](../dataset-cards/r-f15397500abe60db.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [StructSeg2019 Task 2](../dataset-cards/r-f22ce5a1d69ef020.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [StructSeg2019 Task 3](../dataset-cards/r-f58dec11c3b6eb74.md) | thoracic CT | partial | 10 | Training patients shared between tasks 3 and 4. Test overlap unconfirmed. | [1](https://structseg2019.grand-challenge.org/) |
| [StructSeg2019 Task 4](../dataset-cards/r-0ba9ea65b0ef877a.md) | thoracic CT | partial | 10 | Training patients shared between tasks 3 and 4. Test overlap unconfirmed. | [1](https://structseg2019.grand-challenge.org/) |
| [Learn2Reg Lung CT](../dataset-cards/r-c7a75507d7298935.md) | thoracic CT | partial | 8 | Lung registration | [1](https://learn2reg.grand-challenge.org/Datasets/) |
| [Learn2Reg NLST](../dataset-cards/r-b2aba8f511fdbb54.md) | thoracic CT | partial | 10 | Learn2Reg 2022 Task 1. No published one-to-one crosswalk assumed. | [1](https://learn2reg.grand-challenge.org/learn2reg-2022/) [2](https://learn2reg.grand-challenge.org/oncoreg/) |
| [Learn2Reg Abdomen CT-CT](../dataset-cards/r-5d0c7c8070ec09ca.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Learn2Reg Abdomen MR-CT](../dataset-cards/r-fc2996915736a0ad.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Continuous Registration](../dataset-cards/r-451fc2e7f9d23c4c.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [Continuous Registration DIRLAB](../dataset-cards/r-6087dfcc0fd030da.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [Continuous Registration EMPIRE](../dataset-cards/r-b64cf4098595c5b5.md) | thoracic CT | partial | 8 | Lung registration | [1](https://empire10.grand-challenge.org/Details/) |
| [HECKTOR 2020](../dataset-cards/r-d9657b32fc80c686.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [HECKTOR 2021](../dataset-cards/r-9530a5ba125e7156.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [HECKTOR 2022](../dataset-cards/r-687a98250bf59de3.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [VerSe19](../dataset-cards/r-773655dec54155ee.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [VerSe20](../dataset-cards/r-8d8071dc4668d604.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CTSpine1K](../dataset-cards/r-d55b5e4f42a5c339.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://github.com/MIRACLE-Center/CTSpine1K) |
| [CTPelvic1K](../dataset-cards/r-2dda9da1b6531312.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [RibFrac2020](../dataset-cards/r-4b08a3322ca45e44.md) | thoracic CT | partial | 11 | Fracture detection · Fracture classification | [1](https://ribfrac.grand-challenge.org/overview/) |
| [BTCV Abdomen](../dataset-cards/r-6cc77189496164a5.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [BTCV Cervical](../dataset-cards/r-d80501602e975ade.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-HNSCC-FDG-PET-CT (ACRIN 6685)](../dataset-cards/r-4c306c8c8a6a402d.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-DSC-MR-Brain (ACRIN 6677)](../dataset-cards/r-8e2097b0c78e9cec.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-FLT-Breast (ACRIN 6688)](../dataset-cards/r-8d18216e69775a26.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-FMISO-Brain (ACRIN 6684)](../dataset-cards/r-0fcd11c5d786320b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-NSCLC-FDG-PET (ACRIN 6668)](../dataset-cards/r-3d1c7df26234a722.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/acrin-nsclc-fdg-pet/) |
| [AREN0532](../dataset-cards/r-b35bf08c5b1e5a39.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AREN0532-Tumor-Annotations](../dataset-cards/r-1d31da6c43d6fdaf.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AREN0533](../dataset-cards/r-e52e1c38b1adabd9.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AREN0533-Tumor-Annotations](../dataset-cards/r-6c984447b57c2d0d.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=140312904) |
| [AREN0534](../dataset-cards/r-95f54161830a7920.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AHOD0831](../dataset-cards/r-93c95405f4c3e6a5.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AHOD0831-Tumor-Annotations](../dataset-cards/r-f9c500ce2f9d3a53.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [HNSCC-3DCT-RT](../dataset-cards/r-e80a7d5201d857e8.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [HNSCC](../dataset-cards/r-3dc523c7de3981eb.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CT COLONOGRAPHY](../dataset-cards/r-b2294bee1df89c43.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CT-Lymph-Nodes](../dataset-cards/r-7d6aaca8528040f8.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/ct-lymph-nodes/) |
| [CC-Radiomics-Phantom](../dataset-cards/r-b697c8c18f5870a0.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [CC-Radiomics-Phantom-2](../dataset-cards/r-4f3a854ebfd05241.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [CC-Radiomics-Phantom-3](../dataset-cards/r-d2aa315535191c74.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CC-Tumor Heterogeneity](../dataset-cards/r-1255935a6875ff8c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-BLCA](../dataset-cards/r-b194c424cec92d28.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [TCGA-COAD](../dataset-cards/r-c2f3af5d26ef9b6d.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [TCGA-ESCA](../dataset-cards/r-1d9e2bb51ece5688.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-HNSC](../dataset-cards/r-dca180e1733864c7.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-KICH](../dataset-cards/r-8b6a5f904d4f27a3.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-KIRC](../dataset-cards/r-ab0a4dfc81ddce1b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-KIRC-Radiogenomics](../dataset-cards/r-5659ea92f43d6f44.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-KIRP](../dataset-cards/r-a3510377c80d8bd8.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-LIHC](../dataset-cards/r-221efd96868c0a34.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-LUAD](../dataset-cards/r-510b207fdc689aa3.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/tcga-luad/) |
| [TCGA-LUSC](../dataset-cards/r-d122e2fc2f5b0dbf.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/) |
| [TCGA-OV](../dataset-cards/r-e33296b9a1d4905c.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [TCGA-OV-Radiogenomics](../dataset-cards/r-259663a5a1fab273.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-OV-Proteogenomics](../dataset-cards/r-e13b804d7115f94e.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [TCGA-PRAD](../dataset-cards/r-971fe3345c44050f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-READ](../dataset-cards/r-ec08ecdb28afb55e.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TCGA-SARC](../dataset-cards/r-e02ca84db8c3e968.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/tcga-sarc/) |
| [TCGA-UCEC](../dataset-cards/r-a3831c8078bdcc2f.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CPTAC-CCRCC](../dataset-cards/r-1c78ccd94d52ddf2.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CPTAC-GBM](../dataset-cards/r-37e8d76849d14b98.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CPTAC-HNSCC](../dataset-cards/r-59ddd759ca809952.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CPTAC-LSCC](../dataset-cards/r-ae4a89eeb373ae47.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [CPTAC-LUAD](../dataset-cards/r-f1f14f9dd0d63675.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/cptac-luad/) |
| [CPTAC-PDA](../dataset-cards/r-f7e0ebb3377cd778.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CPTAC-SAR](../dataset-cards/r-f8083c5ac2414ce8.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CPTAC-UCEC](../dataset-cards/r-ed0c109614fa9e19.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [NSCLC-Radiomics](../dataset-cards/r-447f19981448a332.md) | thoracic CT | partial | 17 | Lung1. DICOM inventory includes RTSTRUCT and SEG. | [1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) [2](https://www.nature.com/articles/ncomms5006) [3](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| [NSCLC-Radiomics-Genomics](../dataset-cards/r-7edcccff57b9063e.md) | thoracic CT | partial | 17 | Lung3 surgical cohort. A shared publication does not identify Lung1 subjects. | [1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-genomics/) [2](https://www.nature.com/articles/ncomms5006) |
| [NSCLC-Radiogenomics](../dataset-cards/r-95e667f0643b3761.md) | specialized CT | partial | 15 | Radiogenomic association | [1](https://www.cancerimagingarchive.net/collection/nsclc-radiogenomics/) |
| [NSCLC-Cetuximab (RTOG-0617)](../dataset-cards/r-14c9c65a241ac841.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/nsclc-cetuximab/) |
| [NSCLC-Radiomics-Interobserver1](../dataset-cards/r-5bb73d4468524820.md) | thoracic CT | partial | 17 | 22 cases but only 21 with extracted delineations. | [1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-interobserver1/) [2](https://www.nature.com/articles/ncomms5006) |
| [CMB-CRC](../dataset-cards/r-5b5dadb3f0165dd4.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-GEC](../dataset-cards/r-79901dc929ab8554.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-LCA](../dataset-cards/r-f396338e698ca0f4.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [CMB-MEL](../dataset-cards/r-3864d07a1bcfb66d.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-MML](../dataset-cards/r-8c0fc47a4848b9d3.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CMB-PCA](../dataset-cards/r-a19f0806c5ae12f7.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Crowds-Cure-2017](../dataset-cards/r-b0b60a6024c15f93.md) | mixed collection | component_only | 0 | Lung cancer sources are named. Case-level modality remains unconfirmed. | [1](https://www.cancerimagingarchive.net/analysis-result/crowds-cure-2017/) |
| [Crowds-Cure-2018](../dataset-cards/r-3215c28a79ae3ce5.md) | mixed collection | component_only | 0 | Lung cancer sources are named. Case-level modality remains unconfirmed. | [1](https://www.cancerimagingarchive.net/analysis-result/crowds-cure-2018/) |
| [QIN-Breast](../dataset-cards/r-01c915f2d244c340.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [QIN-HEADNECK](../dataset-cards/r-3e159f855289ad80.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [QIN LUNG CT](../dataset-cards/r-84e03e3e77f3bd17.md) | thoracic CT | partial | 15 | Quantitative imaging | [1](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) [2](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) [3](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| [QIN-LungCT-Seg](../dataset-cards/r-76247babc4cf6acc.md) | specialized CT | partial | 13 | Version 3 excludes the Stanford subset. Human and phantom inputs must be separated. | [1](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) [2](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| [QIBA CT-1C](../dataset-cards/r-f0f57b6a75a10d89.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [QIBA-VolCT-1B](../dataset-cards/r-2db0f233aaebeb6e.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/analysis-result/qiba-volct-1b/) |
| [QIBA-CT-Liver-Phantom](../dataset-cards/r-d4c202e72c6c430f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Multi-Modality Vertebra Recognition](../dataset-cards/r-1983b26f00e62b94.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [xVertSeg](../dataset-cards/r-b6fd74b97d7f0404.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Computational Methods and Clinical Applications for Spine Imaging](../dataset-cards/r-7aa648ba7cd3ca58.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ACNS0332](../dataset-cards/r-b8dc0a5e7afe0a13.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [AHEP0731](../dataset-cards/r-6130dcd45188bec1.md) | mixed collection | component_only | 0 | Chest CT assesses metastatic response. No CT-only count inferred. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [Anti-PD-1 Lung](../dataset-cards/r-b8b37ca19edb31c9.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/anti-pd-1_lung/) |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-cc0433994b86efce.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [BREAST-DIAGNOSIS](../dataset-cards/r-2efe81be39f275ac.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CALGB50303](../dataset-cards/r-a548a18f0f45f2a8.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/calgb50303/) |
| [ELCAP Public Lung Image Database](../dataset-cards/r-ee4b3e148be98538.md) | specialized CT | partial | 11 | Nodule detection | [1](http://www.via.cornell.edu/lungdb.html) |
| [GLIS-RT](../dataset-cards/r-48ea85f66cb5bcda.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [HEAR-EU](../dataset-cards/r-ab75fd5539bdc4b6.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Head-Neck Cetuximab (RTOG 0522)](../dataset-cards/r-3d3be8ed6ecb947c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Head-Neck-PET-CT](../dataset-cards/r-0adba3a7e1fc4fe3.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Head-Neck-Radiomics-HN1](../dataset-cards/r-1688fb207b566570.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [LCTSC](../dataset-cards/r-878b7ea009f94896.md) | thoracic CT | partial | 15 | Organs at risk segmentation | [1](https://www.cancerimagingarchive.net/collection/lctsc/) |
| [LDCT-and-Projection-data](../dataset-cards/r-b29df58c2b366b3a.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/ldct-and-projection-data/) |
| [LIDC-IDRI](../dataset-cards/r-8a5741c21124e3ac.md) | thoracic CT | partial | 18 | CT component. The mixed archive includes DX and CR. Reader disagreement was retained. | [1](https://www.cancerimagingarchive.net/collection/lidc-idri/) [2](https://pubmed.ncbi.nlm.nih.gov/21452728/) [3](https://luna16.grand-challenge.org/Data/) [4](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) [5](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) [6](https://www.nature.com/articles/s41597-022-01721-8) [7](https://www.nature.com/articles/s41597-021-00893-z) [8](https://subsolidnodules.grand-challenge.org/) [9](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| [Lung-PET-CT-Dx](../dataset-cards/r-6c1d95b7682ca8aa.md) | specialized CT | partial | 15 | Tumour localization | [1](https://www.cancerimagingarchive.net/collection/lung-pet-ct-dx/) |
| [LungCT-Diagnosis](../dataset-cards/r-2fb79ef7ab49c834.md) | thoracic CT | partial | 15 | Survival stratification | [1](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/) [2](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| [National Lung Screening Trial (NLST)](../dataset-cards/r-50a88ba855f11a9a.md) | specialized CT | partial | 17 | TCIA CT subset. Both imported views describe NLST. Count the CT cohort once. Access to clinical data can differ. | [1](https://www.cancerimagingarchive.net/collection/nlst/) [2](https://pubmed.ncbi.nlm.nih.gov/21714641/) [3](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| [OPC-Radiomics](../dataset-cards/r-e2d75f149dfd061c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Parkinson](../dataset-cards/r-2bdac9228108093b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pediatric-CT-SEG](../dataset-cards/r-670ac49a91da2b9a.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/pediatric-ct-seg/) |
| [Public Lung Database To Address Drug Response](../dataset-cards/r-d33a1f0e914c05f3.md) | thoracic CT | partial | 10 | Drug response assessment | [1](http://www.via.cornell.edu/crpf.html) |
| [QIDW](../dataset-cards/r-2c95ca8c45d9b1f2.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [RIDER Lung PET-CT](../dataset-cards/r-527207dd22f5dd18.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/rider-lung-pet-ct/) |
| [SMIR Full Body CT](../dataset-cards/r-7ce8e97c58d69289.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [SPIE-AAPM Lung CT Challenge](../dataset-cards/r-685b2ecb96b7e33f.md) | thoracic CT | partial | 15 | Nodule classification | [1](https://www.cancerimagingarchive.net/collection/spie-aapm-lung-ct-challenge/) |
| [Vestibular-Schwannoma-SEG](../dataset-cards/r-9b5edf094f7fc3c9.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MM-WHS](../dataset-cards/r-2d4bba301c0b4930.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [Soft-tissue-Sarcoma](../dataset-cards/r-9e7e02b935d72421.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [Seg Soft Tissue](../dataset-cards/r-90dfb9a3bfe30662.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Left Atrial Wall Thickness Challenge](../dataset-cards/r-c43a71c33c1feb01.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MELA22](../dataset-cards/r-25027fcf0e8a32a3.md) | thoracic CT | partial | 10 | Lesion detection | [1](https://mela.grand-challenge.org/Task/) |
| [Head and Neck Auto Segmentation Challenge](../dataset-cards/r-9473ba5d2d58c8f1.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [RSNA STR Pulmonary Embolism Detection](../dataset-cards/r-078c97b6bb456e6f.md) | specialized CT | partial | 11 | Embolism detection | [1](https://pubs.rsna.org/doi/pdf/10.1148/ryai.2021200254?download=true#page=3) |
| [KNIGHT](../dataset-cards/r-7e88a6f48dca17c4.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Data Science Bowl 2017](../dataset-cards/r-8482643510da8f1a.md) | review queue | unresolved | 0 | Resource identified, but the inspected listing does not establish the exact CT subset, labels or release agreement. | [1](https://www.kaggle.com/c/data-science-bowl-2017) |
| [OSIC Pulmonary Fibrosis Progression](../dataset-cards/r-85c66bd231e96b00.md) | thoracic CT | partial | 10 | Disease progression prediction | [1](https://www.kaggle.com/competitions/osic-pulmonary-fibrosis-progression/data?select=test) |
| [The Visible Human Project](../dataset-cards/r-85a57a0b4b7f6f5e.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ABCs](../dataset-cards/r-927139589ba35f8f.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MATCH](../dataset-cards/r-83ed9fe4e5d8fc92.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CTVIE19](../dataset-cards/r-f0e5be5653fe3387.md) | specialized CT | partial | 8 | Ventilation estimation | [1](https://www.aapm.org/org/history/2019AwardsCeremonyProgram.pdf#page=9) |
| [ImageCLEFtuberculosis 2018](../dataset-cards/r-a5cdc9c4fbff2dfb.md) | thoracic CT | partial | 10 | Drug resistance prediction · Tuberculosis typing · Severity scoring | [1](https://www.imageclef.org/2018/tuberculosis) |
| [ImageCLEF 2017 Tuberculosis](../dataset-cards/r-fec7082b862c58ea.md) | thoracic CT | partial | 10 | Drug resistance prediction · Tuberculosis typing | [1](https://www.imageclef.org/2017/tuberculosis) [2](https://www.imageclef.org/2018/tuberculosis) |
| [fastPET-LD](../dataset-cards/r-82bfb95bb32139bf.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Low Dose CT](../dataset-cards/r-0a46cf79534eb47a.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.aapm.org/GrandChallenge/LowDoseCT/) |
| [LUMIC](../dataset-cards/r-85a0ad1a8de30978.md) | mixed collection | component_only | 0 | Simulated respiratory and cardiac phases are not patient acquisitions. | [1](https://lumic.grand-challenge.org/phantom/) |
| [CAD-PE](../dataset-cards/r-c0f6fa7d5c6953f5.md) | specialized CT | partial | 10 | Embolism detection | [1](https://arxiv.org/abs/2003.13440) |
| [ANODE09](../dataset-cards/r-ffb93a09738080d5.md) | thoracic CT | partial | 10 | Nodule detection | [1](https://anode09.grand-challenge.org/Home/) |
| [VESSEL12](../dataset-cards/r-bf70571a68939fe5.md) | thoracic CT | partial | 10 | Vessel segmentation | [1](https://pubmed.ncbi.nlm.nih.gov/25113321/) |
| [RIDER Lung CT](../dataset-cards/r-d0aef039628b45b7.md) | thoracic CT | partial | 15 | Quantitative imaging repeatability | [1](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) [2](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) [3](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| [OpenKBP](../dataset-cards/r-1e3f559f8652bad9.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [CT-vs-PET-Ventilation-Imaging](../dataset-cards/r-27b95d9757fd7766.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/ct-vs-pet-ventilation-imaging/) |
| [HCC-TACE-Seg](../dataset-cards/r-9152a541a7e4d66c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MOOD 2022-abdominal](../dataset-cards/r-045475719e0bd5d6.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [StageII-Colorectal-CT](../dataset-cards/r-001f1335f19c6b9b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Pseudo-PHI-DICOM-Data](../dataset-cards/r-23fb0f88611320e3.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [4D-Lung](../dataset-cards/r-d00a4cba05706b4e.md) | specialized CT | partial | 15 | Motion analysis | [1](https://www.cancerimagingarchive.net/collection/4d-lung/) |
| [Lung Phantom](../dataset-cards/r-1c6750e115da7040.md) | excluded | excluded | 0 | Phantom control, no clinical cohort inferred. |  |
| [NaF PROSTATE](../dataset-cards/r-a2fb1584b843e5b9.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [EndoVis 2022 - P2ILF 3D-CT](../dataset-cards/r-07804dc01f2f694a.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Finding and Measuring Lungs in CT Data](../dataset-cards/r-69f5221a9804907a.md) | review queue | unresolved | 0 | No accessible matching primary record established the imported edition. Do not transfer sample counts or licences from a similar title. |  |
| [SynthRAD2023](../dataset-cards/r-111f0b8127c2faae.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [IACTA-EST2023](../dataset-cards/r-f915d2c62f7e2b34.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [ISBI2023 challenge - APIS](../dataset-cards/r-b6f2ae337c43f421.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [AUTO-RTP](../dataset-cards/r-7c20afd97f750965.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Subsolid Nodules](../dataset-cards/r-18e7f0e3d8fa8811.md) | mixed collection | component_only | 0 | Organizer lists LIDC cases for subsolid nodule segmentation. The announcement does not confirm availability of masks. | [1](https://subsolidnodules.grand-challenge.org/) |
| [DICOM-LIDC-IDRI-Nodules](../dataset-cards/r-2825936c3afc2d8d.md) | thoracic CT | partial | 16 | Only lesions at least 3 mm with characterization. SEG and SR are derived objects. | [1](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| [Burdenko-GBM-Progression](../dataset-cards/r-fafb9593620f594b.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [PDMR-833975-119-R](../dataset-cards/r-e361943d4550e667.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [APOLLO-5-LSCC](../dataset-cards/r-46b9566d71216e02.md) | review queue | unresolved | 0 | Resource identified, but the inspected listing does not establish the exact CT subset, labels or release agreement. | [1](https://www.cancerimagingarchive.net/wp-content/uploads/APOLLO-Imaging-Access-Request-Form_V2Feb2023.pdf#page=1) |
| [APOLLO-5-LUAD](../dataset-cards/r-f21539a62582b323.md) | review queue | unresolved | 0 | Resource identified, but the inspected listing does not establish the exact CT subset, labels or release agreement. | [1](https://www.cancerimagingarchive.net/wp-content/uploads/APOLLO-Imaging-Access-Request-Form_V2Feb2023.pdf#page=1) |
| [APOLLO-5-ESCA](../dataset-cards/r-5ce83a3acc2cb9ff.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [APOLLO-5-PAAD](../dataset-cards/r-b1656b3cc1b65240.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [APOLLO-5-THYM](../dataset-cards/r-26ed0e62dc382622.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-32677c53f7409ecf.md) | specialized CT | partial | 15 | Lesion segmentation | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [LUAD-CT-Survival](../dataset-cards/r-beab487b7d6899b7.md) | thoracic CT | partial | 12 | Survival classification | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| [ARAR0331](../dataset-cards/r-c4cf8686993e9741.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [GammaKnife-Hippocampal](../dataset-cards/r-eda586547cf9d474.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [A091105](../dataset-cards/r-5413b998166ca935.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [Colorectal-Liver-Metastases](../dataset-cards/r-d35398359f07932e.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Head-Neck-CT-Atlas](../dataset-cards/r-2f59b57d07fa5cac.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [NRG-1308 (RTOG 1308)](../dataset-cards/r-6256412425c2ba66.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/nrg-1308/) |
| [Phantom FDA](../dataset-cards/r-e45769e832f18385.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [CTpred-Sunitinib-panNET](../dataset-cards/r-740b8cf886450f31.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [CALGB50303-Tumor-Annotations](../dataset-cards/r-9a1f90f7f7929e15.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [RIDER-LungCT-Seg](../dataset-cards/r-a1a4b9d7fc11b4bb.md) | thoracic CT | partial | 16 | Tumour segmentation | [1](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| [Radiomic-Feature-Standards](../dataset-cards/r-6d9bbbcaf22562b8.md) | specialized CT | partial | 11 | Radiomic feature agreement | [1](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| [PleThora](../dataset-cards/r-d97284088c252bac.md) | thoracic CT | partial | 16 | Thoracic cavity segmentation (402 scans) · Pleural effusion segmentation (78 subjects, 172 files) | [1](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| [MRI-DIR](../dataset-cards/r-0025d0284741ee16.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Ivy Glioblastoma Atlas Project (IvyGAP)](../dataset-cards/r-c58ab1db3647428d.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [RIDER Pilot](../dataset-cards/r-32f0f8fa6abd80d2.md) | mixed collection | component_only | 0 | Mixed acquisitions, derived objects or unpartitioned cohort. No CT-specific participant total inferred. | [1](https://www.cancerimagingarchive.net/collection/rider-pilot/) |
| [RADCURE](../dataset-cards/r-d3b86bab52d3cd31.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Adrenal-ACC-Ki67-Seg](../dataset-cards/r-49c0a19219d6db2c.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Prostate-Anatomical-Edge-Cases](../dataset-cards/r-c5d8c393e7b282ee.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [3D-IRCADb](../dataset-cards/r-bb5703b9f30789a6.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SEG.A. 2023](../dataset-cards/r-8af6914ecf9db3a3.md) | mixed collection | component_only | 0 | Full thoracic coverage of individual angiograms is not confirmed. | [1](https://multicenteraorta.grand-challenge.org/multicenteraorta/) |
| [P2ILF](../dataset-cards/r-87c011dab5120934.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [SynthStrip](../dataset-cards/r-35f259590b1343d5.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [MOOD](../dataset-cards/r-caf8a5ce94094588.md) | review queue | unresolved | 0 | Unconfirmed CT scope or release identity. Check original protocol and series metadata before including in thoracic totals. |  |
| [PENGWIN2024-Task1](../dataset-cards/r-33c8710eb8eae591.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [TriALS2024-Task1](../dataset-cards/r-f87f6c170592baf1.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [TriALS2024-Task2](../dataset-cards/r-bd8c60ee65aff283.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [National Lung Screening Trial (NLST) 2D-Pathology](../dataset-cards/r-a9e61c2f00389070.md) | excluded | excluded | 0 | Histopathology view of NLST. The CT cohort is counted only in the screening archive. |  |
| [QUBIQ2021 3D CT](../dataset-cards/r-1dc7c831f17623d6.md) | excluded | excluded | 0 | Imported target is non-thoracic or phantom-only. No clinical chest cohort counted. |  |
| [orCaScore](../dataset-cards/r-b08acb9e8046f102.md) | specialized CT | partial | 8 | Calcium scoring | [1](https://orcascore.grand-challenge.org/) |
| [INSPECT](../dataset-cards/r-c7fcd4c3ff2f044a.md) | specialized CT | partial | 11 | Diagnosis · Prognosis | [1](https://som-shahlab.github.io/inspect-website/) |
| [BIMCV-R](../dataset-cards/r-ba61cb0b55f85ba8.md) | mixed collection | component_only | 0 | The report pairs are confirmed. Exact thoracic coverage is unresolved. | [1](https://huggingface.co/datasets/cyd0806/BIMCV-R) |
| [Mandibular-CT-Dataset](../dataset-cards/r-6968c74c5f6d6a19.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Semi-TeethSeg](../dataset-cards/r-754acd2a8d7df740.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [COVID-19-NY-SBU](../dataset-cards/r-394e381474a2c33a.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=89096912&src=contextnavchildmode) |
| [ACRIN-HNSCC-FDG-PET-CT (ACRIN 6685)](../dataset-cards/r-2d757c2b25c4806a.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [ACRIN-NSCLC-FDG-PET (ACRIN 6668)](../dataset-cards/r-7fb470e87d8f7499.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/acrin-nsclc-fdg-pet/) |
| [TCGA-LUSC](../dataset-cards/r-a85ce49c221d3cc3.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/) |
| [CPTAC-LSCC](../dataset-cards/r-f69661d44aa1e489.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [CPTAC-LUAD](../dataset-cards/r-0520faa636cbb6ea.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cptac-luad/) |
| [NSCLC-Radiogenomics](../dataset-cards/r-606bfda589fbd316.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/nsclc-radiogenomics/) |
| [Anti-PD-1 Lung](../dataset-cards/r-354d63bd7b873243.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/anti-pd-1_lung/) |
| [Head-Neck-PET-CT](../dataset-cards/r-da673e9ad7e3d85d.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [Lung-PET-CT-Dx](../dataset-cards/r-065c49f63e0ffd8b.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/lung-pet-ct-dx/) |
| [RIDER Lung PET-CT](../dataset-cards/r-73a3b3eaafca312e.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/rider-lung-pet-ct/) |
| [APOLLO-5-LSCC](../dataset-cards/r-7410d2a4a00f1c34.md) | review queue | unresolved | 0 | Resource identified, but the inspected listing does not establish the exact CT subset, labels or release agreement. | [1](https://www.cancerimagingarchive.net/wp-content/uploads/APOLLO-Imaging-Access-Request-Form_V2Feb2023.pdf#page=1) |
| [CMB-LCA](../dataset-cards/r-0d8a2af2113048b6.md) | mixed collection | component_only | 0 | The collection contains CT. The imported modality view does not establish CT availability for each subject. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [CardiacUDC](../dataset-cards/r-46a56d60e885b7f7.md) | excluded | excluded | 0 | Imported target or modality is outside dedicated thoracic CT. This does not exclude incidental coverage in a parent archive. |  |
| [AutoPET](../dataset-cards/r-e47c2942894a9957.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [AutoPET II](../dataset-cards/r-1a06c5a65bc64b39.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [CPTAC-SAR](../dataset-cards/r-a3839fd6b60e006c.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [AHEP0731](../dataset-cards/r-0bfd0a510c5a10f2.md) | mixed collection | component_only | 0 | Chest CT assesses metastatic response. No CT-only count inferred. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [CALGB50303](../dataset-cards/r-b901d7bc56b1cf0b.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/calgb50303/) |
| [QIDW](../dataset-cards/r-e1a0c79e239cab8c.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [fastPET-LD](../dataset-cards/r-70eac69a2b93196d.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [CT-vs-PET-Ventilation-Imaging](../dataset-cards/r-7ec2aaccc909fa4e.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/ct-vs-pet-ventilation-imaging/) |
| [CPTAC-SAR](../dataset-cards/r-704135b7ac9e2642.md) | mixed collection | component_only | 0 | Chest acquisition or region is listed. The full archive denominator is not a chest-only sample count. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [AHEP0731](../dataset-cards/r-7a2cf7c09b17d2f8.md) | mixed collection | component_only | 0 | Chest CT assesses metastatic response. No CT-only count inferred. | [1](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=80969909) |
| [QIDW](../dataset-cards/r-9611bb4ee686588a.md) | review queue | unresolved | 0 | Cross-category CT lead. Thoracic coverage needs a series-level manifest. |  |
| [Learn2Reg ThoraxCBCT](../dataset-cards/r-968c226d1fe7d7ab.md) | specialized CT | partial | 8 | Cross-modality registration | [1](https://learn2reg.grand-challenge.org/oncoreg/) |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [National Lung Screening Trial](https://www.cancerimagingarchive.net/collection/nlst/) | CT table | studies | 73116 |
| [National Lung Screening Trial](https://www.cancerimagingarchive.net/collection/nlst/) | CT reconstructions and series | series | 203099 |
| [National Lung Screening Trial](https://www.cancerimagingarchive.net/collection/nlst/) | DICOM CT image objects | images | 21082265 |
| [National Lung Screening Trial](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Randomized | participants | 53454 |
| [National Lung Screening Trial](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Assigned to CT | participants | 26722 |
| [National Lung Screening Trial](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Assigned to radiography | participants | 26732 |
| [COVID_CT_COVID-CT](https://arxiv.org/abs/2003.13865) | Positive | images | 349 |
| [COVID_CT_COVID-CT](https://arxiv.org/abs/2003.13865) | Positive | patients | 216 |
| [COVID_CT_COVID-CT](https://arxiv.org/abs/2003.13865) | Negative | images | 463 |
| [SARS-COV-2 Ct-Scan Dataset](https://www.medrxiv.org/content/10.1101/2020.04.24.20078584v3) | Paper inventory, no volume equivalence | images | 2482 |
| [SegTHOR](https://arxiv.org/abs/1912.05950) | Training | scans | 40 |
| [SegTHOR](https://arxiv.org/abs/1912.05950) | Test | patients | 20 |
| [CT-RATE](https://huggingface.co/datasets/ibrahimhamamci/CT-RATE) | Including reconstruction variants | volumes | 50188 |
| [LUNA16](https://luna16.grand-challenge.org/Data/) | Reference standard | nodules | 1186 |
| [LUNA16](https://luna16.grand-challenge.org/Data/) | Original list covering 1120 reference nodules | candidates | 551065 |
| [LUNA16](https://zenodo.org/records/3723295) | Zenodo part 1 v3 deposit, not challenge inception | year | 2019 |
| [ATM'22](https://arxiv.org/abs/2303.05745) | Training | scans | 300 |
| [ATM'22](https://arxiv.org/abs/2303.05745) | Validation | scans | 50 |
| [ATM'22](https://arxiv.org/abs/2303.05745) | Testing | scans | 150 |
| [CT Images in COVID-19](https://www.cancerimagingarchive.net/collection/ct-images-in-covid-19/) | Initial presentation | patients | 632 |
| [CT Images in COVID-19](https://www.cancerimagingarchive.net/collection/ct-images-in-covid-19/) | Serial group | patients | 29 |
| [CT Images in COVID-19](https://www.cancerimagingarchive.net/collection/ct-images-in-covid-19/) | Serial group | scans | 121 |
| [STOIC2021](https://stoic2021.grand-challenge.org/stoic-db/) | Public training | patients | 2000 |
| [COV19-CT-DB](https://mlearn.lincoln.ac.uk/eccv-2022-ai-mia/) | COVID | series | 1650 |
| [COV19-CT-DB](https://mlearn.lincoln.ac.uk/eccv-2022-ai-mia/) | Non-COVID | series | 6100 |
| [LNDb](https://lndb.grand-challenge.org/Data/) | Held out with at least two readers | scans | 58 |
| [StructSeg2019 Task 3](https://structseg2019.grand-challenge.org/) | Training | patients | 50 |
| [StructSeg2019 Task 3](https://structseg2019.grand-challenge.org/) | Test | patients | 10 |
| [StructSeg2019 Task 4](https://structseg2019.grand-challenge.org/) | Training | patients | 50 |
| [StructSeg2019 Task 4](https://structseg2019.grand-challenge.org/) | Test | patients | 10 |
| [Continuous Registration EMPIRE](https://empire10.grand-challenge.org/Details/) | Registration benchmark | pairs | 30 |
| [CTSpine1K](https://github.com/MIRACLE-Center/CTSpine1K) | Selected from COVID-19 chest source | scans | 40 |
| [CT-Lymph-Nodes](https://www.cancerimagingarchive.net/collection/ct-lymph-nodes/) | Mediastinal subset | patients | 90 |
| [CT-Lymph-Nodes](https://www.cancerimagingarchive.net/collection/ct-lymph-nodes/) | Mediastinal lymph nodes | nodes | 388 |
| [NSCLC-Radiomics](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) | TCIA imaging table | studies | 422 |
| [NSCLC-Radiomics](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) | CT plus structures and segmentations | objects | 52073 |
| [NSCLC-Radiomics-Interobserver1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-interobserver1/) | With contours | patients | 21 |
| [NSCLC-Radiomics-Interobserver1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-interobserver1/) | Radiation oncologists | readers | 5 |
| [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | Original experiment | scans | 41 |
| [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | Tumour volumes | volumes | 52 |
| [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | Original nine per volume | segmentations | 468 |
| [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) | Version 3 SEG table | objects | 378 |
| [CALGB50303](https://www.cancerimagingarchive.net/collection/calgb50303/) | Chest, abdomen and pelvis staging | patients | 155 |
| [LIDC-IDRI](https://www.cancerimagingarchive.net/collection/lidc-idri/) | Original reading protocol | cases | 1018 |
| [LIDC-IDRI](https://www.cancerimagingarchive.net/collection/lidc-idri/) | Mixed CT, DX and CR inventory | objects | 244527 |
| [LIDC-IDRI](https://pubmed.ncbi.nlm.nih.gov/21452728/) | Called a nodule by at least one reader | lesions | 7371 |
| [LIDC-IDRI](https://pubmed.ncbi.nlm.nih.gov/21452728/) | At least one reader marked a nodule of at least 3 mm | lesions | 2669 |
| [LIDC-IDRI](https://pubmed.ncbi.nlm.nih.gov/21452728/) | All four marked a nodule of at least 3 mm | lesions | 928 |
| [National Lung Screening Trial (NLST)](https://www.cancerimagingarchive.net/collection/nlst/) | CT table | studies | 73116 |
| [National Lung Screening Trial (NLST)](https://www.cancerimagingarchive.net/collection/nlst/) | CT reconstructions and series | series | 203099 |
| [National Lung Screening Trial (NLST)](https://www.cancerimagingarchive.net/collection/nlst/) | DICOM CT image objects | images | 21082265 |
| [National Lung Screening Trial (NLST)](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Randomized | participants | 53454 |
| [National Lung Screening Trial (NLST)](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Assigned to CT | participants | 26722 |
| [National Lung Screening Trial (NLST)](https://pubmed.ncbi.nlm.nih.gov/21714641/) | Assigned to radiography | participants | 26732 |
| [Pediatric-CT-SEG](https://www.cancerimagingarchive.net/collection/pediatric-ct-seg/) | Chest-abdomen-pelvis or abdomen-pelvis | examinations | 359 |
| [DICOM-LIDC-IDRI-Nodules](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) | Linked archive studies | studies | 883 |
| [DICOM-LIDC-IDRI-Nodules](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) | Combined SEG and SR | objects | 13718 |
| [LUAD-CT-Survival](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) | Lower survival quartile | cases | 20 |
| [LUAD-CT-Survival](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) | Upper survival quartile | cases | 20 |
| [LUAD-CT-Survival](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) | LungCT-Diagnosis | cases | 3 |
| [LUAD-CT-Survival](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) | QIN Lung CT | cases | 37 |
| [Radiomic-Feature-Standards](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) | LIDC cases previously used by QIN | scans | 10 |
| [PleThora](https://www.cancerimagingarchive.net/analysis-result/plethora/) | Cavity segmentation | scans | 402 |
| [PleThora](https://www.cancerimagingarchive.net/analysis-result/plethora/) | Effusion subset | subjects | 78 |
| [PleThora](https://www.cancerimagingarchive.net/analysis-result/plethora/) | Effusion segmentations | files | 172 |
| [INSPECT](https://som-shahlab.github.io/inspect-website/) | CTPA examinations | studies | 23248 |
| [BIMCV-R](https://huggingface.co/datasets/cyd0806/BIMCV-R) | Paired reports, whole release | series | 8069 |
