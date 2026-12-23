# Chest CT from acquisition to derived supervision

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/ct.json) · [GRAPHML](../../data/exports/evolution/ct.graphml) · [SVG](../../assets/figures/evolution/ct.svg) · [PDF](../../assets/figures/evolution/ct.pdf) · [HTML](../../assets/figures/evolution/ct.html)

LIDC preserved variation across readers [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/). The same source supported consensus-filtered detection [TB](https://luna16.grand-challenge.org/Data/), interoperable representation [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) and classification from a cropped field of view [TD](https://www.nature.com/articles/s41597-022-01721-8). These targets differ even when the anatomy is shared. QIN also used LIDC material alongside repeat acquisitions and phantom data to examine algorithm variability [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/).

The screening trial [TI](https://www.cancerimagingarchive.net/collection/nlst/) later supplied registration inputs [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/). PleThora [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) retained Lung1 observations [TK](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) and introduced new anatomical targets. In contrast, the tuberculosis benchmark explicitly reports both repeat imaging and additional participants for typing [TN](https://www.imageclef.org/2018/tuberculosis). The expansion is documented, but acquisition specifically commissioned for the benchmark is not established.

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2011 | Archive v1 | [LIDC-IDRI](../../dataset-cards/r-8a5741c21124e3ac.md) | Clinical and screening centres | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) |
| 2011 | Trial paper | [NLST](../../dataset-cards/r-50a88ba855f11a9a.md) | Randomized screening trial | [TI](https://www.cancerimagingarchive.net/collection/nlst/) [TP](https://pubmed.ncbi.nlm.nih.gov/21714641/) |
| 2012 | Archive v1 | [RIDER Lung CT](../../dataset-cards/r-d0aef039628b45b7.md) | Same-day imaging | [TF](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) |
| 2014 | Archive v1 | [QIN Lung CT](../../dataset-cards/r-84e03e3e77f3bd17.md) | Moffitt | [TH](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) |
| 2014 | Archive v1 | [Lung1](../../dataset-cards/r-447f19981448a332.md) | Radiotherapy cohort | [TK](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) |
| 2014 | Archive v1 | [LungCT-Diagnosis](../../dataset-cards/r-2fb79ef7ab49c834.md) | Contrast-enhanced diagnostic CT | [TU](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/) |
| 2015 | Archive v1 | [QIN-LungCT-Seg](../../dataset-cards/r-76247babc4cf6acc.md) | Multisite and phantom inputs | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| 2017 | Challenge paper | [LUNA16](../../dataset-cards/r-aa8a2bf4eadd8659.md) | LIDC-IDRI | [TB](https://luna16.grand-challenge.org/Data/) [TO](https://pubmed.ncbi.nlm.nih.gov/28732268/) |
| 2017 | Archive citation | [LUAD-CT-Survival](../../dataset-cards/r-beab487b7d6899b7.md) | Two Moffitt resources | [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| 2017 | Task edition | [ImageCLEF TB 17](../../dataset-cards/r-fec7082b862c58ea.md) | TB benchmark | [TM](https://www.imageclef.org/2017/tuberculosis) |
| 2018 | Archive v1 | [DICOM-LIDC](../../dataset-cards/r-2825936c3afc2d8d.md) | LIDC-IDRI XML | [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| 2018 | Task edition | [ImageCLEF TB 18](../../dataset-cards/r-a5cdc9c4fbff2dfb.md) | 2017 benchmark and additions | [TN](https://www.imageclef.org/2018/tuberculosis) |
| 2019 | Challenge edition | [StructSeg OAR](../../dataset-cards/r-f58dec11c3b6eb74.md) | Radiotherapy cohort | [TV](https://structseg2019.grand-challenge.org/) |
| 2019 | Challenge edition | [StructSeg GTV](../../dataset-cards/r-0ba9ea65b0ef877a.md) | Radiotherapy cohort | [TW](https://structseg2019.grand-challenge.org/) |
| 2020 | Archive v1 | [RIDER LungCT-Seg](../../dataset-cards/r-a1a4b9d7fc11b4bb.md) | RIDER Lung CT | [TG](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| 2020 | Archive v1 | [PleThora](../../dataset-cards/r-d97284088c252bac.md) | Lung1 | [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| 2020 | Archive v1 | [Feature Standards](../../dataset-cards/r-6d9bbbcaf22562b8.md) | QIN and digital reference objects | [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| 2021 | Paper | [LoDoPaB-CT](../../dataset-cards/r-99cdef724c252d70.md) | LIDC-IDRI | [TR](https://www.nature.com/articles/s41597-021-00893-z) |
| 2022 | Challenge | [Learn2Reg NLST](../../dataset-cards/r-b2aba8f511fdbb54.md) | NLST | [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| 2023 | Paper | NoduleMNIST3D | LIDC-IDRI | [TD](https://www.nature.com/articles/s41597-022-01721-8) |
| 2024 | Final workshop | OncoReg NLST | Learn2Reg follow-up | [TQ](https://learn2reg.grand-challenge.org/oncoreg/) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/ct.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E57 | StructSeg OAR ↔ StructSeg GTV | overlap | The challenge specifies the same 50 training patients for both tasks. No test overlap inferred. | [TV](https://structseg2019.grand-challenge.org/) [TW](https://structseg2019.grand-challenge.org/) |
| E58 | LIDC-IDRI → LoDoPaB-CT | benchmark | Clinical image data supply reference images for simulated low-photon measurements and reconstruction. | [TR](https://www.nature.com/articles/s41597-021-00893-z) |
| E59 | QIN-LungCT-Seg → Feature Standards | benchmark | The standardization archive names ten LIDC scans previously used by QIN and adds digital reference objects. | [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| E60 | LIDC-IDRI → Feature Standards | derivation | The authors trace the clinical scans to LIDC. This is the same input path as QIN, not ten additional scans. | [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| E61 | QIN Lung CT → LUAD-CT-Survival | integration | The survival study attributes 37 subjects to QIN Lung CT. | [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| E62 | LungCT-Diagnosis → LUAD-CT-Survival | integration | Three named cases from LungCT-Diagnosis complete the survival sample. | [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| E63 | LIDC-IDRI → LUNA16 | benchmark | Selection and reader agreement define the detection target. Candidates form a second track. | [TB](https://luna16.grand-challenge.org/Data/) [TO](https://pubmed.ncbi.nlm.nih.gov/28732268/) |
| E64 | LIDC-IDRI → DICOM-LIDC | derivation | XML annotations are reconstructed and converted to SEG and SR with computed measurements. | [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| E65 | LIDC-IDRI → NoduleMNIST3D | benchmark | The authors crop LIDC nodules and binarize reader suspicion, excluding intermediate ratings. | [TD](https://www.nature.com/articles/s41597-022-01721-8) |
| E67 | LIDC-IDRI → QIN-LungCT-Seg | integration | LIDC is one named input. Repeated algorithm runs supply additional masks. | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| E68 | RIDER Lung CT → QIN-LungCT-Seg | integration | The archive lists RIDER CT as an input to the comparison. | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| E69 | QIN Lung CT → QIN-LungCT-Seg | integration | The archive identifies QIN Lung CT among the source collections. | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| E70 | RIDER Lung CT → RIDER LungCT-Seg | derivation | A blinded reader delineated tumour volumes on repeat CT from 31 participants. | [TG](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| E71 | NLST → Learn2Reg NLST | benchmark | Learn2Reg identifies NLST screening data for registration rather than outcome prediction. | [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| E72 | Learn2Reg NLST → OncoReg NLST | benchmark | Organizers explicitly extend the existing NLST registration task with lesion supervision. | [TQ](https://learn2reg.grand-challenge.org/oncoreg/) |
| E73 | Lung1 → PleThora | derivation | The same CT data support new thoracic cavity and effusion masks. | [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| E74 | ImageCLEF TB 17 → ImageCLEF TB 18 | benchmark | The organizers explicitly describe additional patients and scans for typing and a severity task. | [TN](https://www.imageclef.org/2018/tuberculosis) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| LIDC-IDRI | Thoracic CT with reader-specific XML | 1018 cases | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) |
| NLST | Longitudinal low-dose CT screening studies | Longitudinal screening | [TI](https://www.cancerimagingarchive.net/collection/nlst/) [TP](https://pubmed.ncbi.nlm.nih.gov/21714641/) |
| RIDER Lung CT | Same-day repeat CT | Repeat acquisitions | [TF](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) |
| QIN Lung CT | Moffitt CT examinations | 47 subjects | [TH](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) |
| Lung1 | Pretreatment CT with outcomes | 422 patients | [TK](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) |
| LungCT-Diagnosis | Diagnostic contrast-enhanced CT | 61 subjects | [TU](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/) |
| QIN-LungCT-Seg | Clinical and phantom CT | Mixed sources | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| LUNA16 | Selected CT volume or supplied candidate coordinates | 888 selected scans | [TB](https://luna16.grand-challenge.org/Data/) [TO](https://pubmed.ncbi.nlm.nih.gov/28732268/) |
| LUAD-CT-Survival | Presurgical CT and seeded tumour masks | 40 selected cases | [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| ImageCLEF TB 17 | Chest CT | Patient CT | [TM](https://www.imageclef.org/2017/tuberculosis) |
| DICOM-LIDC | LIDC XML linked to source CT | Derived objects | [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| ImageCLEF TB 18 | Chest CT | Repeat and new patients | [TN](https://www.imageclef.org/2018/tuberculosis) |
| StructSeg OAR | Radiotherapy planning CT | 50 training patients | [TV](https://structseg2019.grand-challenge.org/) |
| StructSeg GTV | Radiotherapy planning CT | Same training patients | [TW](https://structseg2019.grand-challenge.org/) |
| RIDER LungCT-Seg | RIDER repeat CT | 31 patients reused | [TG](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| PleThora | Lung1 CT linked to NIfTI masks | 402 scans reused | [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| Feature Standards | LIDC scans and digital reference objects | Ten clinical CTs and digital objects | [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| LoDoPaB-CT | Simulated low-photon measurements | Simulated measurements | [TR](https://www.nature.com/articles/s41597-021-00893-z) |
| Learn2Reg NLST | Paired screening lung CT | Paired scans | [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| NoduleMNIST3D | Normalized 28 × 28 × 28 nodule crop | Crops only | [TD](https://www.nature.com/articles/s41597-022-01721-8) |
| OncoReg NLST | Intra-patient follow-up CT | Added lesion annotation | [TQ](https://learn2reg.grand-challenge.org/oncoreg/) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| LIDC-IDRI | Lesion marks and contour attributes | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) |
| NLST | Diagnosis and follow-up | [TI](https://www.cancerimagingarchive.net/collection/nlst/) [TP](https://pubmed.ncbi.nlm.nih.gov/21714641/) |
| RIDER Lung CT | Paired acquisitions | [TF](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) |
| QIN Lung CT | NSCLC cohort membership | [TH](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) |
| Lung1 | Manual gross tumour volume and outcomes | [TK](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) |
| LungCT-Diagnosis | Quantitative features and survival | [TU](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/) |
| QIN-LungCT-Seg | Repeated DICOM segmentations | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| LUNA16 | Nodule centres and diameters;Candidate labels | [TB](https://luna16.grand-challenge.org/Data/) [TO](https://pubmed.ncbi.nlm.nih.gov/28732268/) |
| LUAD-CT-Survival | Survival quartile and radiomic features | [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| ImageCLEF TB 17 | Resistance;TB type | [TM](https://www.imageclef.org/2017/tuberculosis) |
| DICOM-LIDC | DICOM SEG and structured reports | [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| ImageCLEF TB 18 | Resistance;TB type;Severity | [TN](https://www.imageclef.org/2018/tuberculosis) |
| StructSeg OAR | Organ at risk contours | [TV](https://structseg2019.grand-challenge.org/) |
| StructSeg GTV | Gross tumour volume contours | [TW](https://structseg2019.grand-challenge.org/) |
| RIDER LungCT-Seg | Gross tumour delineations | [TG](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| PleThora | Bilateral cavity masks;Pleural effusion masks | [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| Feature Standards | Cross-software feature measurements | [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| LoDoPaB-CT | Reference CT image | [TR](https://www.nature.com/articles/s41597-021-00893-z) |
| Learn2Reg NLST | Displacement field | [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| NoduleMNIST3D | Binary reader rating, level 3 excluded | [TD](https://www.nature.com/articles/s41597-022-01721-8) |
| OncoReg NLST | Lesion annotations | [TQ](https://learn2reg.grand-challenge.org/oncoreg/) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| LIDC-IDRI → LoDoPaB-CT | Nodule detection, Nodule characterization | Low-dose CT reconstruction | Reconstruction | Task reformulation, Benchmark construction | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TR](https://www.nature.com/articles/s41597-021-00893-z) |
| QIN-LungCT-Seg → Feature Standards | Segmentation reproducibility | Radiomic feature agreement | Software agreement | Task reformulation, Dataset combination, Benchmark construction | [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| LIDC-IDRI → Feature Standards | Nodule detection, Nodule characterization | Radiomic feature agreement | Software agreement | Task reformulation | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TS](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) |
| QIN Lung CT → LUAD-CT-Survival | Quantitative imaging | Survival classification | Survival classification | Task reformulation, Dataset combination | [TH](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| LungCT-Diagnosis → LUAD-CT-Survival | Survival stratification | Survival classification | Survival classification | Task reformulation, Dataset combination | [TU](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/) [TT](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) |
| LIDC-IDRI → LUNA16 | Nodule detection, Nodule characterization | Nodule detection, False positive reduction | Detection and candidate ranking | Task reformulation, Benchmark construction | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TB](https://luna16.grand-challenge.org/Data/) [TO](https://pubmed.ncbi.nlm.nih.gov/28732268/) |
| LIDC-IDRI → DICOM-LIDC | Nodule detection, Nodule characterization | Nodule segmentation, Nodule characterization | Interoperable measurements | Annotation enrichment, Format conversion | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) |
| LIDC-IDRI → NoduleMNIST3D | Nodule detection, Nodule characterization | Malignancy rating classification | Binary rating prediction | Task reformulation, Benchmark construction | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TD](https://www.nature.com/articles/s41597-022-01721-8) |
| LIDC-IDRI → QIN-LungCT-Seg | Nodule detection, Nodule characterization | Segmentation reproducibility | Repeatability analysis | Annotation enrichment, Synthetic annotation generation, Dataset combination | [TA](https://www.cancerimagingarchive.net/collection/lidc-idri/) [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| RIDER Lung CT → QIN-LungCT-Seg | Quantitative imaging repeatability | Segmentation reproducibility | Repeatability analysis | Annotation enrichment, Synthetic annotation generation, Dataset combination | [TF](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| QIN Lung CT → QIN-LungCT-Seg | Quantitative imaging | Segmentation reproducibility | Repeatability analysis | Annotation enrichment, Synthetic annotation generation, Dataset combination | [TH](https://www.cancerimagingarchive.net/collection/qin-lung-ct/) [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) |
| RIDER Lung CT → RIDER LungCT-Seg | Quantitative imaging repeatability | Tumour segmentation | Tumour contouring | Re-annotation, Annotation enrichment | [TF](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) [TG](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) |
| NLST → Learn2Reg NLST | Lung cancer screening | Image registration | Spatial correspondence | Task reformulation, Benchmark construction | [TI](https://www.cancerimagingarchive.net/collection/nlst/) [TP](https://pubmed.ncbi.nlm.nih.gov/21714641/) [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) |
| Learn2Reg NLST → OncoReg NLST | Image registration | Registration evaluation | Lesion correspondence | Annotation enrichment, Benchmark construction | [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/) [TQ](https://learn2reg.grand-challenge.org/oncoreg/) |
| Lung1 → PleThora | Prognostic radiomics | Thoracic cavity segmentation, Pleural effusion segmentation | Anatomy and fluid localization | Annotation enrichment, Task reformulation | [TK](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) [TL](https://www.cancerimagingarchive.net/analysis-result/plethora/) |
| ImageCLEF TB 17 → ImageCLEF TB 18 | Drug resistance prediction, Tuberculosis typing | Drug resistance prediction, Tuberculosis typing, Severity scoring | Severity scoring | Dataset expansion, Annotation enrichment, Task reformulation, Benchmark construction | [TM](https://www.imageclef.org/2017/tuberculosis) [TN](https://www.imageclef.org/2018/tuberculosis) |

## Unresolved relationships

- E66 · LUNA16 ↔ NoduleMNIST3D. Both select from LIDC. No matched lesion identifiers establish overlap or direct reuse. [TB](https://luna16.grand-challenge.org/Data/) [TD](https://www.nature.com/articles/s41597-022-01721-8)
- How many LUNA16 candidates have corresponding DICOM segmentations? Different selection criteria require a scan and lesion crosswalk [TB](https://luna16.grand-challenge.org/Data/) [TC](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/).
- Which NLST rounds entered registration and which participants recur across tasks? Trial membership alone is insufficient [TI](https://www.cancerimagingarchive.net/collection/nlst/) [TJ](https://learn2reg.grand-challenge.org/learn2reg-2022/).
- Which cases survive the change to QIN version 3? Its archive documents the loss of one source subset [TE](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/).

## Source register

- TA · [LIDC-IDRI documentation](https://www.cancerimagingarchive.net/collection/lidc-idri/)
- TB · [LUNA16 documentation](https://luna16.grand-challenge.org/Data/)
- TC · [DICOM-LIDC documentation](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/)
- TD · [NoduleMNIST3D documentation](https://www.nature.com/articles/s41597-022-01721-8)
- TE · [QIN-LungCT-Seg documentation](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/)
- TF · [RIDER Lung CT documentation](https://www.cancerimagingarchive.net/collection/rider-lung-ct/)
- TG · [RIDER LungCT-Seg documentation](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/)
- TH · [QIN Lung CT documentation](https://www.cancerimagingarchive.net/collection/qin-lung-ct/)
- TI · [NLST documentation](https://www.cancerimagingarchive.net/collection/nlst/)
- TJ · [Learn2Reg NLST documentation](https://learn2reg.grand-challenge.org/learn2reg-2022/)
- TK · [Lung1 documentation](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/)
- TL · [PleThora documentation](https://www.cancerimagingarchive.net/analysis-result/plethora/)
- TM · [ImageCLEF TB 17 documentation](https://www.imageclef.org/2017/tuberculosis)
- TN · [ImageCLEF TB 18 documentation](https://www.imageclef.org/2018/tuberculosis)
- TO · [LUNA16 paper](https://pubmed.ncbi.nlm.nih.gov/28732268/)
- TP · [NLST paper](https://pubmed.ncbi.nlm.nih.gov/21714641/)
- TQ · [OncoReg NLST documentation](https://learn2reg.grand-challenge.org/oncoreg/)
- TR · [LoDoPaB-CT documentation](https://www.nature.com/articles/s41597-021-00893-z)
- TS · [Feature Standards documentation](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/)
- TT · [LUAD-CT-Survival documentation](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406)
- TU · [LungCT-Diagnosis documentation](https://www.cancerimagingarchive.net/collection/lungct-diagnosis/)
- TV · [StructSeg OAR documentation](https://structseg2019.grand-challenge.org/)
- TW · [StructSeg GTV documentation](https://structseg2019.grand-challenge.org/)
