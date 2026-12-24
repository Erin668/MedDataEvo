# Pathology verification audit

[Evolution](pathology_evolution.md) · [Field evidence](../data/exports/pathology_verified.jsonl) · [Changes](../data/exports/pathology_corrections.csv) · [Lineage](../data/exports/pathology_lineage.jsonl) · [Statistics](../analysis/pathology/statistics.json)

Screened 270 imported JSON rows representing 254 release records. README copies are excluded from the denominator. The screen covers every Histopathology and Microscopy row. Secondary screening used names, modalities, anatomy, disease terms and TCIA collection tables. It retains negative and uncertain results, including radiology projects with linked tissue resources. A release record can be a task view or a mirror. Counts are record counts, not unique cohorts.

**116 partial reviews, 45 component-only records, 86 unresolved, 7 excluded, 0 fully verified.** A partial review establishes individual fields only. 116 records have 401 changed field comparisons including terminology normalization, missing values and exclusions. 22 releases have 47 separate original task views. No release was physically split or merged.

![Scope](../assets/figures/pathology_scope.svg)

## Evidence rules

The review used accessible author pages, repository metadata, article abstracts, indexed extracts and full texts where available. Some imported links were inaccessible or missing. A source in the context column can document a related dataset without authenticating the imported copy. A component-only match verifies a named download, without transferring its counts to the full release. Mixed projects can have separate radiology and pathology populations. Linked cohorts have insufficient evidence for independent pathology samples. Adjacent microscopy tasks are separated from diagnostic datasets. Candidate mirror descriptions and inherited labels remain outside verified fields.

The table at the end groups pathology downloads by source URL. It uses the first identified tissue download row, not every historical version. Counts refer to the source's subjects and images columns. For NLST this is the primary tumor row. A subject may be an animal. A TCIA version 1 date refers to the initial archive version and does not date later additions. Publication dates use the associated study's bibliographic metadata. An annotation count is distinct from an image count.

BCNB numbering follows the organizer's ordered list of feasible tasks. The challenge explicitly names the first task. Counts stay at parent level unless endpoint completeness is documented. The BreakHis magnification table and CBC split arithmetic have internal conflicts. Their disputed totals are withheld. Unknown annotation totals remain absent. No cross-release sample total or patient-level deduplication is claimed. Related views indicate a review lead only. Publication year refers to a paper, release year to a specific deposit. Uploader licence labels do not establish rights to underlying sources.

## Coverage by source category

| Category | Imported rows |
|---|---|
| Histopathology | 114 |
| 3D CT Datasets | 38 |
| Microscopy | 34 |
| 3D PET Datasets | 17 |
| CT Datasets | 13 |
| 3D MR Datasets | 11 |
| MRI Datasets | 8 |
| 3D Ultrasound Datasets | 7 |
| Ultrasound | 6 |
| PET | 6 |
| X-ray Datasets | 4 |
| Fundus Photography | 3 |
| 3D Other Datasets | 3 |
| Dermoscopy | 2 |
| Others | 2 |
| OCT | 1 |
| Endoscopy | 1 |

## Fields with direct evidence

| Field | Records |
|---|---|
| publication_year | 34 |
| release_year | 40 |
| medical_specialty | 109 |
| anatomical_region | 99 |
| disease | 95 |
| imaging_modality | 110 |
| number_of_patients | 11 |
| number_of_images | 31 |
| number_of_volumes | 0 |
| number_of_frames | 0 |
| number_of_videos | 0 |
| input_structure | 116 |
| output_structure | 94 |
| annotation_type | 94 |
| annotation_granularity | 77 |
| original_tasks | 91 |
| original_data_source | 10 |
| subsequent_tasks | 4 |
| access_type | 39 |
| licence | 48 |
| dataset_name | 30 |
| representation | 1 |
| supervision | 12 |
| target_capabilities | 15 |
| sample_representation | 3 |
| number_of_qa_pairs | 1 |
| number_of_annotators | 10 |
| official_split | 13 |

## Review register

Follow each card for task denominators and the JSONL for source-specific gaps. Blank references indicate no usable match.

| Record | Scope | Status | Fields | Notes or tasks | Sources |
|---|---|---|---|---|---|
| [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [ImageCLEF 2016](../dataset-cards/r-5c13abbf631884c7.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) | mixed | unresolved | 0 | PathMNIST subset only. Nine tissue classes with 89996 training, 10004 validation and 7180 test images. No benchmark-wide pathology total. | [1](https://medmnist.com/v1) |
| [National Lung Screening Trial](../dataset-cards/r-afa77b7c4bf75464.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/nlst/) |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | mixed | unresolved | 0 | PathMNIST subset only. Nine tissue classes with 89996 training, 10004 validation and 7180 test images. No benchmark-wide pathology total. | [1](https://medmnist.com/v1) |
| [CMB-CRC](../dataset-cards/r-4bd021462dd58f28.md) | mixed | partial | 6 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-GEC](../dataset-cards/r-af79519cc860fb3b.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) | mixed | partial | 10 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CMB-MML](../dataset-cards/r-b4a7eed192755573.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-mml/) |
| [CMB-PCA](../dataset-cards/r-e3d4ba085a4bda58.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-pca/) |
| [CPTAC-LSCC_CT_PET](../dataset-cards/r-fcf818872593857b.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-057c487810ce7aec.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [CMB-LCA](../dataset-cards/r-15aa74b94a2a0db9.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [ImageCLEF 2016 (Duplicate)](../dataset-cards/r-ee13fa1cbc9fd28d.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) | mixed | unresolved | 0 | PathMNIST subset only. Nine tissue classes with 89996 training, 10004 validation and 7180 test images. No benchmark-wide pathology total. | [1](https://medmnist.com/v1) |
| [ImageCLEF 2016](../dataset-cards/r-8199174b7886c34a.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [CMB-CRC](../dataset-cards/r-163b5e01970b507f.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [ImageCLEF 2016](../dataset-cards/r-1c11c51bb44eb5d8.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [CMB-CRC](../dataset-cards/r-198c5fda736ec9e0.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-MML](../dataset-cards/r-39745bf928fb82fb.md) | mixed | partial | 6 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-mml/) |
| [CMB-PCA](../dataset-cards/r-4e3843dfe6bbdb81.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-pca/) |
| [ICDC-Glioma (GLIOMA01)_3D-MR](../dataset-cards/r-3b69c7d5faece774.md) | mixed | unresolved | 0 | Canine glioma collection. 76 subjects with pathology versus 57 with radiology. The intersection is not inferred. | [1](https://www.cancerimagingarchive.net/collection/icdc-glioma/) |
| [Prostate Fused-MRI-Pathology](../dataset-cards/r-8d4db1d2ec8698dc.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/prostate-fused-mri-pathology/) |
| [CMB-LCA](../dataset-cards/r-42fded8d1bcb7458.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [ImageCLEF 2015](../dataset-cards/r-042358a366fe1ce8.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2015/medical) |
| [ImageCLEF 2016](../dataset-cards/r-56e284a2d3cb76bb.md) | unresolved | unresolved | 0 | No accessible authoritative match. Inspect the original link and confirm the edition, units and rights before correction. |  |
| [PANDA_radboud](../dataset-cards/r-88e889b627f88d39.md) | component | partial | 9 | Radboud development set. 1028 cases and 5160 biopsies. Excludes tuning and validation sets. | [1](https://www.nature.com/articles/s41591-021-01620-2) [2](https://www.wouterbulten.nl/thesis/panda-challenge/) |
| [Gleason](../dataset-cards/r-519ca2409418f42c.md) | pathology | partial | 9 | H&E tissue microarray cores. | [1](https://gleason2019.grand-challenge.org/Home/) |
| [PathologyVQA](../dataset-cards/r-7f47348d590ed2d1.md) | pathology | partial | 11 | Image-question pairs are repeated observations of source images. | [1](https://arxiv.org/abs/2003.10286) [2](https://pathvqachallenge.grand-challenge.org) |
| [SLN-Breast](../dataset-cards/r-2b64ad84ab4f4303.md) | pathology | partial | 18 | 36 positive slides from 27 patients. | [1](https://www.cancerimagingarchive.net/collection/sln-breast/) |
| [MoNuSeg](../dataset-cards/r-2c31ec27036ed0f1.md) | pathology | partial | 15 | TCGA H&E fields. Approximately 22000 nuclear boundaries in training. | [1](https://monuseg.grand-challenge.org/Data/) [2](https://doi.org/10.1109/tmi.2019.2947628) |
| [MoNuSAC2020](../dataset-cards/r-e6bb82ae8e7dcb16.md) | pathology | partial | 13 | Epithelial cells, lymphocytes, macrophages and neutrophils. | [1](https://monusac-2020.grand-challenge.org/) [2](https://doi.org/10.1109/tmi.2021.3085712) [3](https://monusac-2020.grand-challenge.org/Data/) |
| [DigestPath19](../dataset-cards/r-f0f241275a6ee0ec.md) | pathology | partial | 9 | Signet ring cell detection · Colorectal tissue screening | [1](https://digestpath2019.grand-challenge.org/Home/) |
| [CAMELYON17](../dataset-cards/r-46065efbb1802264.md) | pathology | partial | 17 | 1000 slides grouped into five per patient. Additional CAMELYON16 material is documented. | [1](https://camelyon17.grand-challenge.org/Data/) [2](https://doi.org/10.1093/gigascience/giy065) |
| [ANHIR](../dataset-cards/r-d5e01803e55bb5f8.md) | pathology | partial | 7 | Histology registration | [1](https://anhir.grand-challenge.org/) |
| [Overlapping Cervical Cells](../dataset-cards/r-6ad5b8f4e77bf507.md) | pathology | partial | 8 | Do not combine synthetic images and donor counts. | [1](https://cs.adelaide.edu.au/~carneiro/isbi14_challenge/dataset.html) |
| [MIDOG2022](../dataset-cards/r-c2be547a7a5f499e.md) | pathology | partial | 12 | Includes 150 human breast cases from MIDOG 2021 as well as canine material. | [1](https://midog.deepmicroscopy.org/2022/the-dataset) [2](https://zenodo.org/records/6547151) |
| [ACROBAT](../dataset-cards/r-f3b9b0677507be9e.md) | pathology | partial | 11 | ACROBAT 2022 benchmark. | [1](https://acrobat.grand-challenge.org/) [2](https://doi.org/10.1038/s41597-023-02422-6) |
| [BRIGHT](../dataset-cards/r-46d486551aa2fe91.md) | pathology | partial | 9 | Cancer risk classification · Lesion subtyping | [1](https://rc.signalprocessingsociety.org/conferences/isbi-2022/spsisbi22vid0010) |
| [CoNIC2022](../dataset-cards/r-bd0c4f252e0f15b8.md) | pathology | partial | 10 | Colon H&E fields. | [1](https://conic-challenge.grand-challenge.org/) [2](https://grand-challenge.org/blogs/conic-challenge/) |
| [PanNuke](../dataset-cards/r-81e9ada5473e7017.md) | pathology | partial | 10 | PanNuke nucleus instance and type annotations. Warwick has moved its landing page. | [1](https://warwick.ac.uk/fac/sci/dcs/research/tia/data/pannuke) [2](https://arxiv.org/pdf/2003.10778) [3](https://warwick.ac.uk/fac/sci/dcs/research/tia/data/pannuke/) [4](https://arxiv.org/abs/2306.15350) |
| [Malignant Lymphoma Cls](../dataset-cards/r-db09f3420b6756a7.md) | candidate | unresolved | 0 | Possible IICBU lymphoma collection. Mirror mapping not established. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6448331/) |
| [PAIP2021](../dataset-cards/r-d70a9df6fdec1cd1.md) | pathology | partial | 7 | Perineural invasion detection | [1](https://paip2021.grand-challenge.org/) |
| [Breast Cancer Cell Seg](../dataset-cards/r-d141158901006f11.md) | candidate | unresolved | 0 | UCSB lists 58 breast H&E images with masks. Mirror equivalence unknown. | [1](https://bioimage.ucsb.edu/research/bio-segmentation) |
| [Histopathologic Cancer Det](../dataset-cards/r-ae3b64904ee6a6b1.md) | candidate | unresolved | 0 | Competition description reports PCam reuse. Exact partitions require confirmation. | [1](https://github.com/science-machine/biomlbench/blob/main/biomlbench/tasks/kaggle/histopathologic-cancer-detection/description.md) |
| [HuBMAP](../dataset-cards/r-11bf79460ed4145c.md) | pathology | partial | 8 | Renal component only. | [1](https://www.nature.com/articles/s42003-023-04848-5) |
| [ACDC-LungHP](../dataset-cards/r-683b0095675520a4.md) | pathology | partial | 9 | Tumor segmentation (200 H&E biopsy samples in stage one) · Histologic subtyping | [1](https://acdc-lunghp.grand-challenge.org/) |
| [SegPC 2021](../dataset-cards/r-3ba0d3145f16d9f7.md) | pathology | partial | 9 | Plasma cell segmentation | [1](https://segpc-2021.grand-challenge.org/SegPC-2021/) |
| [MIDOG2021](../dataset-cards/r-6cf01016e29b4865.md) | pathology | partial | 10 | Human breast cancer, multiple scanners. | [1](https://midog.deepmicroscopy.org/2021) [2](https://midog.deepmicroscopy.org/2022/the-dataset) |
| [Dermofit Image Library](../dataset-cards/r-cdfdf508bc5f1b34.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://licensing.edinburgh-innovations.ed.ac.uk/product/dermofit-image-library) [2](https://homepages.inf.ed.ac.uk/rbf/DERMOFIT/datasets.htm) [3](https://arxiv.org/pdf/2512.21472) |
| [Weakly Supervised Cell Seg](../dataset-cards/r-4a5cf284b1337f84.md) | adjacent | partial | 6 | General microscopy benchmark. | [1](https://neurips22-cellseg.grand-challenge.org/) |
| [TIGER-wsibulk](../dataset-cards/r-478458e1329d7d4f.md) | pathology | partial | 9 | TIGER WSIBULK. Biopsies and surgical resections. | [1](https://tiger.grand-challenge.org/Data/) |
| [BCI](../dataset-cards/r-dfa5eb9d5d2dac92.md) | pathology | partial | 11 | 3896 training and 977 test pairs. H&E input and HER2 IHC target. | [1](https://bci.grand-challenge.org/) |
| [WSSS4LUAD](../dataset-cards/r-5c9891db22bc42b5.md) | pathology | partial | 13 | 49 GDPH and 14 TCGA training slides. Training labels can overlap. Validation 40 patches and test 80 patches. No patient disjointness inferred. | [1](https://wsss4luad.grand-challenge.org) |
| [Breast Cancer Seg](../dataset-cards/r-427448f3a93fa293.md) | pathology | partial | 12 | Over 20000 region annotations from TCGA. | [1](https://bcsegmentation.grand-challenge.org) [2](https://tiger.grand-challenge.org/Data/) |
| [NuCLS](../dataset-cards/r-86e10afb29d0e89e.md) | pathology | partial | 12 | Over 220000 labeled nuclei across TCGA breast subsets. | [1](https://nucls.grand-challenge.org/NuCLS/) [2](https://tiger.grand-challenge.org/Data/) |
| [PAIP2020](../dataset-cards/r-557e38ac7804b407.md) | pathology | partial | 8 | Molecular subtyping | [1](https://paip2020.grand-challenge.org/Home/) |
| [HEROHE](../dataset-cards/r-897005bf48b66d24.md) | pathology | partial | 14 | Research use. Training set released October 2019. | [1](https://ecdp2020.grand-challenge.org/Home/) [2](https://doi.org/10.3390/jimaging8080213) |
| [Lymphocyte Assessment](../dataset-cards/r-85fdf6514c843c71.md) | pathology | partial | 8 | CD3 and CD8 stained sections. | [1](https://lysto.grand-challenge.org/) |
| [LYON19](../dataset-cards/r-feb3cedf46d247af.md) | pathology | partial | 9 | Lymphocyte detection | [1](https://lyon19.grand-challenge.org/Data/) |
| [GlaS](../dataset-cards/r-63cffefd9c318070.md) | pathology | partial | 12 | 16 H&E sections. Section count does not determine patient count. | [1](https://tugraz.elsevierpure.com/ws/portalfiles/portal/46062262/1603.00275v2.pdf) [2](https://doi.org/10.1016/j.media.2016.08.008) |
| [CoNSeP](../dataset-cards/r-84503767a2cab2cc.md) | pathology | partial | 13 | 41 H&E tiles from 16 whole slides, one slide per patient. The mirror manifest has not been audited. | [1](https://arxiv.org/pdf/1912.12378) [2](https://wrap.warwick.ac.uk/id/eprint/126044/1/WRAP-HoVer-Net-simultaneous-segmentation-classification-images-Graham-2019.pdf) |
| [PCam](../dataset-cards/r-2265d168fde7d1e4.md) | candidate | unresolved | 0 | PCam mirror. Original benchmark has 327680 tiles. Imported mirror contents not independently compared. | [1](https://github.com/basveeling/pcam) |
| [LC25000](../dataset-cards/r-cafde5da9e4f68bb.md) | pathology | partial | 10 | 5000 images per class. Augmented images are not independent cases. Imported mirror contents not independently compared. | [1](https://arxiv.org/abs/1912.12142) |
| [PanNuke (Seg)](../dataset-cards/r-a1a760d5bf342aa0.md) | pathology | partial | 13 | Separate repository packaging. Check source folds before pooling with PanNuke. | [1](https://warwick.ac.uk/fac/sci/dcs/research/tia/data/pannuke) [2](https://arxiv.org/pdf/2003.10778) [3](https://huggingface.co/datasets/RationAI/PanNuke) |
| [BreakHis (40x)](../dataset-cards/r-fa98f62c1452bd5e.md) | pathology | partial | 16 | 40x row lists 1995 but class counts 652 and 1370 do not sum to it. Page also reports both 9109 and 7909 overall. No single total accepted. | [1](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) [2](https://doi.org/10.1109/tbme.2015.2496264) |
| [SICAPv2](../dataset-cards/r-818b2293d0e28d79.md) | pathology | partial | 9 |  Imported mirror contents not independently compared. | [1](https://data.mendeley.com/datasets/9xxm58dvs3/2) |
| [Kumar](../dataset-cards/r-41687e65383529c4.md) | candidate | unresolved | 0 | Possible overlap with the 2017 Kumar nuclei material cited by MoNuSeg. File match unresolved. | [1](https://monuseg.grand-challenge.org/Data/) |
| [HErlev](../dataset-cards/r-67c4dc83430a4635.md) | candidate | unresolved | 0 | Herlev study located. Imported scale and version need reconciliation. | [1](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0330103) |
| [CRC100K](../dataset-cards/r-7d8ba9a4bee1099f.md) | pathology | partial | 11 | NCT-CRC-HE-100K distribution. Distinguish validation set. Imported mirror contents not independently compared. | [1](https://api.datacite.org/dois/10.5281/zenodo.1214456) |
| [BRCA-M2C](../dataset-cards/r-269826593d107029.md) | pathology | partial | 9 | TCGA breast patches downsampled to 20x. Imported mirror contents not independently compared. | [1](https://github.com/TopoXLab/Dataset-BRCA-M2C/blob/main/readme.md) |
| [warwick](../dataset-cards/r-bc851226e8f6ed4b.md) | candidate | unresolved | 0 | Warwick title alone cannot establish a GlaS copy. | [1](https://tugraz.elsevierpure.com/ws/portalfiles/portal/46062262/1603.00275v2.pdf) |
| [CRAG](../dataset-cards/r-512999406907024a.md) | candidate | unresolved | 0 | CRAG source comparison lists 173 training and 40 test images. The import links to an augmentation and conversion repository. | [1](https://arxiv.org/pdf/2309.07394) [2](https://arxiv.org/pdf/1912.12378) |
| [Chaoyang](../dataset-cards/r-516737a8b876077b.md) | candidate | unresolved | 0 | Later analysis describes 6160 patches. Unable to establish the Drive version. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12508467/) |
| [CMB-GEC](../dataset-cards/r-db9ce831e9a2e83a.md) | mixed | partial | 6 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [CMB-PCA](../dataset-cards/r-fd0b544813ae6dc4.md) | mixed | partial | 6 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-pca/) |
| [AGGC22](../dataset-cards/r-32015dafca29e581.md) | pathology | partial | 9 | Gleason pattern segmentation | [1](https://aggc22.grand-challenge.org/) |
| [TUPAC](../dataset-cards/r-a12aa14c7e19fa8b.md) | pathology | partial | 9 | Proliferation assessment · Mitotic figure detection | [1](https://tupac.grand-challenge.org/TUPAC/) |
| [Prostate Fused-MRI-Pathology](../dataset-cards/r-c2dd53033641e637.md) | pathology | partial | 15 | 28 MRI subjects. Pathology download table lists 16 subjects and 114 images. | [1](https://www.cancerimagingarchive.net/collection/prostate-fused-mri-pathology/) [2](https://doi.org/10.1002/jmri.24975) |
| [Malaria Cell Image Dataset](../dataset-cards/r-530a30bb4b4893e1.md) | pathology | partial | 11 | Balanced cell crops. Separate the cell collection from other NIH downloads. | [1](https://lhncbc.nlm.nih.gov/LHC-downloads/downloads.html) [2](https://doi.org/10.7717/peerj.4568) |
| [HEp-2 Cell Classification](../dataset-cards/r-58ad45161e0a768e.md) | candidate | unresolved | 0 | HEp-2 comparison available. Edition and split unresolved. | [1](https://www.mdpi.com/2079-9292/8/1/20) |
| [Breast Cancer Cell Seg Dataset](../dataset-cards/r-cf8637b5c2b801d0.md) | candidate | unresolved | 0 | UCSB lists 58 breast H&E images with masks. Mirror equivalence unknown. | [1](https://bioimage.ucsb.edu/research/bio-segmentation) |
| [TIGER-wsirois](../dataset-cards/r-3d64f68a9f3b876e.md) | pathology | partial | 12 | 195 whole slides. BCSS contributes tissue regions. NuCLS supplies annotations converted into fixed-size cell boxes. | [1](https://tiger.grand-challenge.org/Data/) |
| [TIGER-wsitils](../dataset-cards/r-1251eabf50b1a6ae.md) | pathology | partial | 10 | TIGER WSITILS. One visual score per slide. | [1](https://tiger.grand-challenge.org/Data/) |
| [Breast Cancer Cell Seg 2](../dataset-cards/r-0331d2fffcc8d81d.md) | candidate | unresolved | 0 | UCSB lists 58 breast H&E images with masks. Mirror equivalence unknown. | [1](https://bioimage.ucsb.edu/research/bio-segmentation) |
| [Malignant Lymphoma Cls Dataset](../dataset-cards/r-d81c3117e041fb7c.md) | candidate | unresolved | 0 | Possible IICBU lymphoma collection. Mirror mapping not established. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6448331/) |
| [Lung and Colon Histopathology](../dataset-cards/r-77dcbced177eae83.md) | candidate | unresolved | 0 | Candidate LC25000 mirror. No file comparison. | [1](https://arxiv.org/abs/1912.12142) |
| [FocusPath](../dataset-cards/r-c09a5a257742b267.md) | candidate | unresolved | 0 | FocusPath used by FocusLiteNN. Hosted subset identity uncertain. | [1](https://ivc.uwaterloo.ca/code/FocusLiteNN/FocusLiteNN.html) |
| [Blood Cell Images](../dataset-cards/r-ea518a326aef7059.md) | candidate | unresolved | 0 | Possible augmented blood cell collection. Underlying patient and crop counts unresolved. | [1](https://ijcrt.org/papers/IJCRT2305684.pdf) |
| [Colorectal Histology MNIST](../dataset-cards/r-ad678f3ead81b105.md) | pathology | partial | 12 | 150 by 150 pixel histology patches. | [1](https://api.datacite.org/dois/10.5281/zenodo.53169) |
| [BreakHis 100x](../dataset-cards/r-b7911c648c9a1081.md) | candidate | unresolved | 0 | 100x source table lists 2081 images. Mirror not reconciled. | [1](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) |
| [BreakHis 200x](../dataset-cards/r-3b3d4d57d9e2035e.md) | candidate | unresolved | 0 | 200x source table lists 2013 images. Mirror not reconciled. | [1](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) |
| [BreakHis 400x](../dataset-cards/r-e6b666cb1cb61dbc.md) | candidate | unresolved | 0 | 400x source table lists 1820 images. Mirror not reconciled. | [1](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) |
| [BCNB Task-1](../dataset-cards/r-abfe584424c7b92f.md) | pathology | partial | 14 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) [2](https://doi.org/10.3389/fonc.2021.759007) [3](https://bcnb.grand-challenge.org/) |
| [BCNB Task-2](../dataset-cards/r-0f30c60d5a684c72.md) | pathology | partial | 11 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) |
| [BCNB Task-3](../dataset-cards/r-bc03abe5cd710518.md) | pathology | partial | 11 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) |
| [BCNB Task-4](../dataset-cards/r-161baf1d389be259.md) | pathology | partial | 11 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) |
| [BCNB Task-5](../dataset-cards/r-5cb291ca653f45c7.md) | pathology | partial | 11 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) |
| [BCNB Task-6](../dataset-cards/r-6d90040ef6f4d303.md) | pathology | partial | 11 | Shared BCNB cohort of 1058 patients. Task follows organizer list order. Per-target missingness unreported. | [1](https://bcnb.grand-challenge.org/Home/) |
| [PANDA](../dataset-cards/r-27665052ef55a16d.md) | pathology | partial | 11 | Combined development set. 2113 cases and 10616 biopsies. Excludes tuning and validation sets. | [1](https://www.nature.com/articles/s41591-021-01620-2) [2](https://doi.org/10.1038/s41591-021-01620-2) [3](https://www.wouterbulten.nl/thesis/panda-challenge/) |
| [PANDA_karolinska](../dataset-cards/r-b49a1e5c6b6905e9.md) | component | partial | 9 | Karolinska development set. 1085 cases and 5456 biopsies. Excludes tuning and validation sets. | [1](https://www.nature.com/articles/s41591-021-01620-2) [2](https://www.wouterbulten.nl/thesis/panda-challenge/) |
| [PAIP 2023](../dataset-cards/r-f6673bc60a63464f.md) | pathology | partial | 8 | Pancreatic tumor cellularity estimation · Colon transfer evaluation | [1](https://2023paip.grand-challenge.org/) |
| [ATEC23](../dataset-cards/r-766d96a383e1f005.md) | pathology | partial | 8 | Treatment response prediction | [1](https://github.com/cwwang1979/MICCAI_ATEC23challenge) |
| [ACROBAT2023](../dataset-cards/r-d3152a59596ee18a.md) | component | partial | 9 | Check the edition before reusing ACROBAT 2022 splits. | [1](https://acrobat.grand-challenge.org/overview/) |
| [OCELOT2023](../dataset-cards/r-790ccf3948ef4b6c.md) | pathology | partial | 8 | Paired cell and tissue fields at different scales. | [1](https://ocelot2023.grand-challenge.org/datasets/) |
| [OCEAN](../dataset-cards/r-d75171538dcdf264.md) | pathology | partial | 10 | Ovarian cancer subtyping · Outlier detection | [1](https://api.datacite.org/dois/10.5281/zenodo.7844718) |
| [Endo-Aid](../dataset-cards/r-2f602d93a5187f10.md) | pathology | partial | 9 | Pipelle biopsies. | [1](https://endo-aid.grand-challenge.org/) |
| [PAIP2023](../dataset-cards/r-ee0e4f5f82ac27ee.md) | pathology | partial | 8 | Pancreatic tumor cellularity estimation · Colon transfer evaluation | [1](https://2023paip.grand-challenge.org/) |
| [PatchCamelyon](../dataset-cards/r-ffdfa70019e66527.md) | pathology | partial | 13 | 96 by 96 pixel tiles derived from CAMELYON16. MIT applies to code. | [1](https://github.com/basveeling/pcam) |
| [Bone Marrow Cytomorphology](../dataset-cards/r-65546ddf961991cf.md) | pathology | partial | 22 | Expert-labeled marrow smear images. | [1](https://www.cancerimagingarchive.net/collection/bone-marrow-cytomorphology_mll_helmholtz_fraunhofer/) [2](https://doi.org/10.1182/blood.2020010568) |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-b8076fd8fd4ce949.md) | pathology | partial | 13 | Slide images and histologic compartments mapped onto CT. | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [HNSCC-mIF-mIHC](../dataset-cards/r-7b6d560041fbeafe.md) | pathology | partial | 19 | The same sections were stained twice and registered. Tissue and cell observations share patient identity. | [1](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) [2](https://doi.org/10.1007/978-3-031-43987-2_68) |
| [SN-AM](../dataset-cards/r-b8cb4ba17b9bfab1.md) | pathology | partial | 18 | 90 B-ALL and 100 multiple myeloma images. The archive has a mismatch between study and subject counts. | [1](https://www.cancerimagingarchive.net/collection/sn-am/) [2](https://doi.org/10.1016/j.media.2020.101788) |
| [Ovarian Bevacizumab Response](../dataset-cards/r-88de31bfcf033761.md) | pathology | partial | 19 | The narrative describes 288 H&E slides from 78 patients. The download table lists 285 images. The version difference is unresolved. | [1](https://www.cancerimagingarchive.net/collection/ovarian-bevacizumab-response/) [2](https://doi.org/10.1016/j.compmedimag.2022.102093) |
| [CMB-LCA](../dataset-cards/r-c334e71e65bb40f7.md) | mixed | partial | 6 | Cancer Moonshot Biobank collection with whole-slide and radiology data. Current tissue subset shown separately. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [CPTAC-COAD](../dataset-cards/r-e5ae432d93705d9f.md) | pathology | partial | 10 |  | [1](https://www.cancerimagingarchive.net/collection/cptac-coad/) |
| [Hungarian-Colorectal-Screening](../dataset-cards/r-2f8a0007762a3123.md) | pathology | partial | 18 | Whole-slide row only. ICD-10 codes are attached to each slide. Cropped patches are separate. | [1](https://www.cancerimagingarchive.net/collection/hungarian-colorectal-screening/) [2](https://doi.org/10.1038/s41597-022-01450-y) |
| [DLBCL-Morphology](../dataset-cards/r-32f32c78c7ac643d.md) | pathology | partial | 14 | 42 tissue microarray scans contain cores from 209 cases. An additional whole-slide series covers 149 cases. No disjoint patient union inferred. | [1](https://www.cancerimagingarchive.net/collection/dlbcl-morphology/) |
| [CPTAC-OV](../dataset-cards/r-1e4f7516055701a8.md) | pathology | partial | 10 |  | [1](https://www.cancerimagingarchive.net/collection/cptac-ov/) |
| [CODEX imaging of HCC](../dataset-cards/r-29706bfebe04ba57.md) | pathology | partial | 11 | Single cell phenotyping. Do not equate cell and image counts. | [1](https://www.cancerimagingarchive.net/collection/codex-imaging-of-hcc/) [2](https://doi.org/10.1016/j.cell.2023.07.026) |
| [Prostate-MRI](../dataset-cards/r-195938c1d3c3e000.md) | candidate | unresolved | 0 | Biopsy confirmed cohort. MRI and pathology file types require separate review. | [1](https://www.cancerimagingarchive.net/collection/prostate-mri/) |
| [CPTAC-BRCA](../dataset-cards/r-8034158be86d7125.md) | pathology | partial | 10 |  | [1](https://www.cancerimagingarchive.net/collection/cptac-brca/) |
| [AML-Cytomorphology_LMU](../dataset-cards/r-372c4fc48c9e073b.md) | pathology | partial | 20 | Includes 100 patients with AML and 100 controls. | [1](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_lmu/) [2](https://doi.org/10.1038/s42256-019-0101-9) |
| [MiMM_SBILab](../dataset-cards/r-13496275ecd4b64a.md) | pathology | partial | 10 |  | [1](https://www.cancerimagingarchive.net/collection/mimm_sbilab/) |
| [Pan-Cancer-Nuclei-Seg](../dataset-cards/r-6d883cd58fdd86c4.md) | pathology | partial | 15 | 1365 patches with instance masks are one part of the TCGA analysis release. | [1](https://www.cancerimagingarchive.net/analysis-result/pan-cancer-nuclei-seg/) [2](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=64685083) |
| [TIL-WSI-TCGA](../dataset-cards/r-382cf8367373ec80.md) | pathology | partial | 15 | TCGA analysis maps. 5202 images and 4759 subjects in the cited table. | [1](https://www.cancerimagingarchive.net/analysis-result/til-wsi-tcga/) |
| [C-NMC 2019](../dataset-cards/r-1eecd2a288b15686.md) | pathology | partial | 17 | Split descriptions total 15114 cell images, while the mixed-format archive row lists 15135. Public final test labels are withheld. No reconciled total. | [1](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) |
| [CPTAC-AML](../dataset-cards/r-680e2a575fcbc7e1.md) | pathology | partial | 9 | Imported 122 matches an older slide table. Retain latest table separately. | [1](https://www.cancerimagingarchive.net/collection/cptac-aml/) |
| [CATCH](../dataset-cards/r-4a346a7aefd67746.md) | pathology | partial | 22 | Canine cases excluded from human patient counts. | [1](https://www.cancerimagingarchive.net/collection/catch/) [2](https://pubmed.ncbi.nlm.nih.gov/36167846/) |
| [NADT-Prostate](../dataset-cards/r-ef58ceea47509d16.md) | pathology | partial | 9 |  | [1](https://www.cancerimagingarchive.net/collection/nadt-prostate/) |
| [HER2 tumor ROIs](../dataset-cards/r-c83a8a69df02243a.md) | pathology | partial | 18 | The study includes HER2-positive and negative samples. The two prediction objectives have different denominators. | [1](https://www.cancerimagingarchive.net/collection/her2-tumor-rois/) [2](https://doi.org/10.1038/s41379-021-00911-w) |
| [CRC_FFPE-CODEX_CellNeighs](../dataset-cards/r-09521edbf19ba24b.md) | pathology | partial | 12 | 140 tissue regions and 35 patients in the study. Repository image count has a different denominator. | [1](https://www.cancerimagingarchive.net/collection/crc_ffpe-codex_cellneighs/) [2](https://doi.org/10.1016/j.cell.2020.07.005) |
| [Post-NAT-BRCA](../dataset-cards/r-a93b43a614cd22d2.md) | pathology | partial | 18 | Post-treatment breast resections with residual tumor annotations and clinical tables. | [1](https://www.cancerimagingarchive.net/collection/post-nat-brca/) |
| [Osteosarcoma Tumor Assessment](../dataset-cards/r-b3a154d79f330577.md) | pathology | partial | 22 | Four patients selected from 50 archival cases. Two pathologists divided the annotation work. Each tile has one label. | [1](https://www.cancerimagingarchive.net/collection/osteosarcoma-tumor-assessment/) [2](https://doi.org/10.1007/978-3-319-59575-7_2) |
| [Quilt-1M](../dataset-cards/r-a6b8aad437755f76.md) | pathology | partial | 6 | Count is specific to the repository description. Reconcile with other Quilt releases. | [1](https://github.com/wisdomikezogwo/quilt1m) |
| [ImageCLEF 2015](../dataset-cards/r-4afcef733acec7ca.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2015/medical) |
| [ImageCLEF 2016](../dataset-cards/r-1bf989677a87e175.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [CMB-MEL](../dataset-cards/r-c12cfe1615bd875c.md) | pathology | partial | 10 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CellTracking2019](../dataset-cards/r-cdf528d450707e0c.md) | candidate | unresolved | 0 | Multi-edition benchmark. No edition-specific counts transferred. | [1](https://celltrackingchallenge.net/) |
| [CREMI](../dataset-cards/r-71a035efaaab0612.md) | adjacent | partial | 6 | Connectomics reference material. | [1](https://cremi.org) |
| [Bacteria Detection](../dataset-cards/r-cbb01130186cc9cb.md) | unresolved | unresolved | 0 | No accessible authoritative match. Inspect the original link and confirm the edition, units and rights before correction. |  |
| [Blood Cell Images](../dataset-cards/r-9f413c8737b674fd.md) | candidate | unresolved | 0 | Possible augmented blood cell collection. Underlying patient and crop counts unresolved. | [1](https://ijcrt.org/papers/IJCRT2305684.pdf) |
| [Leukemia Classification](../dataset-cards/r-7f9f8477cf6aa4b0.md) | candidate | unresolved | 0 | Scale resembles C-NMC. No proof of identity. | [1](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) |
| [CellTracking2021](../dataset-cards/r-112c11fa129efc08.md) | candidate | unresolved | 0 | Edition-specific data not established. | [1](https://celltrackingchallenge.net/) |
| [B-ALL Classification](../dataset-cards/r-b274b74e613b9efc.md) | candidate | unresolved | 0 | Possible C-NMC task. Competition and archive identity not confirmed. | [1](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) |
| [2018 Data Science Bowl](../dataset-cards/r-a9fa68825b01fe8a.md) | adjacent | partial | 8 | Nucleus segmentation | [1](https://www.nature.com/articles/s41592-019-0612-7) [2](https://doi.org/10.1038/s41592-019-0612-7) |
| [GSB2016](../dataset-cards/r-45ea7f23819e6870.md) | candidate | unresolved | 0 | GSB2016 links to ImageCLEF. Identity is not established. | [1](https://www.imageclef.org/2016/medical) |
| [OCCISC (SemSeg)](../dataset-cards/r-47a239861c0b10f4.md) | candidate | unresolved | 0 | Shared ISBI challenge. Semantic export unconfirmed. | [1](https://cs.adelaide.edu.au/~carneiro/isbi14_challenge/dataset.html) |
| [ICIAR 2018 (Microscopy)](../dataset-cards/r-d916067d97d9f684.md) | pathology | partial | 18 | H&E microscopy. Each class has 100 images. Two experts excluded disagreements. | [1](https://iciar2018-challenge.grand-challenge.org/Dataset/) [2](https://doi.org/10.1016/j.media.2019.05.010) [3](https://www.sciencedirect.com/science/article/pii/S1361841518307941) |
| [CBC (Counting)](../dataset-cards/r-5f464bc1d2bd2192.md) | pathology | partial | 8 | README states 360 images. Its train, validation and test counts sum to 420. Archive reuse and split overlap need verification. | [1](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset) |
| [HuSHeM](../dataset-cards/r-3e8fee1e1adcd93e.md) | candidate | unresolved | 0 | Sperm image record located. Head crop correspondence unresolved. | [1](https://data.mendeley.com/datasets/tt3yj2pf38/2) |
| [Kaggle-HPA](../dataset-cards/r-1df37d58c4a9b079.md) | adjacent | partial | 5 | Subcellular localization | [1](https://www.proteinatlas.org/news/2023-01-04/a-crowd-sourced-competition-to-extract-single-cell-features-from-bioimages) |
| [nanni2016texture](../dataset-cards/r-a4d4dea21be1c566.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0149399) |
| [Corneal Endothelial Cell](../dataset-cards/r-81cb4f93b32526d7.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://www.nature.com/articles/s41598-019-41034-2) |
| [Corneal Nerve](../dataset-cards/r-494767e017d26e20.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://www.research.unipd.it/retrieve/7ac816d4-3f32-4045-b6f3-c77ce47bf8df/s11760-023-02790-x.pdf) |
| [Corneal Nerve Tortuosity](../dataset-cards/r-ef9acf961f1b047f.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://pubmed.ncbi.nlm.nih.gov/21775658/) |
| [Cervix93 Cytology](../dataset-cards/r-f2c194829981d38d.md) | pathology | partial | 11 | 93 stacks with corresponding extended depth of field images and 2705 manual point annotations. | [1](https://github.com/parham-ap/cytology_dataset) |
| [DLBCL-Morph](../dataset-cards/r-19f231ad2c131ab9.md) | pathology | partial | 5 | 209 diffuse large B-cell lymphoma cases with geometric features from tissue microarrays. | [1](https://github.com/stanfordmlgroup/DLBCL-Morph) |
| [2-PM Vessel Dataset](../dataset-cards/r-d0c74f0d9df19a63.md) | unresolved | unresolved | 0 | No accessible authoritative match. Inspect the original link and confirm the edition, units and rights before correction. |  |
| [BBBC041](../dataset-cards/r-3c449d8b727788ae.md) | pathology | partial | 10 | Approximately 80000 cells. Multiple source sites. | [1](https://bbbc.broadinstitute.org/BBBC041) |
| [FMD](../dataset-cards/r-ce6e59b029a79ac9.md) | adjacent | partial | 5 | Denoising | [1](https://github.com/yinhaoz/denoising-fluorescence) |
| [Blood Cell Detection](../dataset-cards/r-9b2897050e7c0a88.md) | candidate | unresolved | 0 | A similarly sized later deposit cannot authenticate the original package. | [1](https://data.mendeley.com/datasets/pjs2h8xtym/1) |
| [Tuberculosis Image](../dataset-cards/r-d40e8870ccd8929a.md) | candidate | unresolved | 0 | Related sputum microscopy study. No verified version link. | [1](https://data.mendeley.com/datasets/34gymtj5yc/2) |
| [MHSMA](../dataset-cards/r-ec94afe721b4094d.md) | pathology | partial | 10 | Two crop sizes. Do not add the same examples twice. | [1](https://github.com/soroushj/mhsma-dataset) |
| [ICIAR 2018 (Microscopy)](../dataset-cards/r-06429531c69f0b8c.md) | pathology | partial | 17 | H&E microscopy. Each class has 100 images. Two experts excluded disagreements. | [1](https://iciar2018-challenge.grand-challenge.org/Dataset/) [2](https://doi.org/10.1016/j.media.2019.05.010) [3](https://www.sciencedirect.com/science/article/pii/S1361841518307941) |
| [ImageCLEF 2016](../dataset-cards/r-ce3e446857e69adf.md) | mixed | unresolved | 0 | Medical figure benchmark contains microscopy categories. No pathology count inferred from the full benchmark. | [1](https://www.imageclef.org/2016/medical) |
| [CellTracking2024](../dataset-cards/r-957b15799479f28a.md) | candidate | unresolved | 0 | Edition-specific data not established. | [1](https://celltrackingchallenge.net/) |
| [CellTracking2022](../dataset-cards/r-4e8ee74406360143.md) | candidate | unresolved | 0 | Edition-specific data not established. | [1](https://celltrackingchallenge.net/) |
| [CellTracking2023](../dataset-cards/r-aa1b7c2aeaf3a4cb.md) | candidate | unresolved | 0 | Edition-specific data not established. | [1](https://celltrackingchallenge.net/) |
| [OCCISC (InstSeg)](../dataset-cards/r-ad7993f44212ef9a.md) | candidate | unresolved | 0 | Shared ISBI challenge. Instance export unconfirmed. | [1](https://cs.adelaide.edu.au/~carneiro/isbi14_challenge/dataset.html) |
| [CBC (Detection)](../dataset-cards/r-9aea25b7c7bc6fe3.md) | pathology | partial | 8 | README states 360 images. Its train, validation and test counts sum to 420. Archive reuse and split overlap need verification. | [1](https://github.com/MahmudulAlam/Complete-Blood-Cell-Count-Dataset) |
| [ICIAR 2018 (WSI)](../dataset-cards/r-bb69cd5a2f4d89ef.md) | pathology | partial | 17 | BACH slide track. | [1](https://iciar2018-challenge.grand-challenge.org/Dataset/) [2](https://doi.org/10.1016/j.media.2019.05.010) [3](https://www.sciencedirect.com/science/article/pii/S1361841518307941) |
| [CMB-CRC](../dataset-cards/r-fbbf9511b177fe6a.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-GEC](../dataset-cards/r-3117e097c4b58380.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [CMB-MEL](../dataset-cards/r-67bae33f394536a3.md) | pathology | partial | 10 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CPTAC-LSCC_CT_PET](../dataset-cards/r-b1616aba1ad04993.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [MITOS-ATYPIA-14](../dataset-cards/r-ad54b8bf1f595cc2.md) | pathology | partial | 9 | Mitotic figure detection · Nuclear atypia grading | [1](https://mitos-atypia-14.grand-challenge.org/) |
| [PBC_dataset_normal_DIB](../dataset-cards/r-426cddc8befdd39a.md) | pathology | partial | 13 | Normal cells collected with CellaVision DM96. | [1](https://api.datacite.org/dois/10.17632/snkd93bnjr.1) [2](https://doi.org/10.1016/j.dib.2020.105474) |
| [TCGA-BLCA](../dataset-cards/r-b194c424cec92d28.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. The collection provides a tissue slide search link. | [1](https://www.cancerimagingarchive.net/collection/tcga-blca/) |
| [TCGA-COAD](../dataset-cards/r-c2f3af5d26ef9b6d.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-coad/) |
| [TCGA-ESCA](../dataset-cards/r-1d9e2bb51ece5688.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-esca/) |
| [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. The collection provides a tissue slide search link. | [1](https://www.cancerimagingarchive.net/collection/tcga-gbm/) |
| [TCGA-HNSC](../dataset-cards/r-dca180e1733864c7.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. The collection provides a tissue slide search link. | [1](https://www.cancerimagingarchive.net/collection/tcga-hnsc/) |
| [TCGA-KICH](../dataset-cards/r-8b6a5f904d4f27a3.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-kich/) |
| [TCGA-KIRC](../dataset-cards/r-ab0a4dfc81ddce1b.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-kirc/) |
| [TCGA-KIRC-Radiogenomics](../dataset-cards/r-5659ea92f43d6f44.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-kirc-radiogenomics/) |
| [TCGA-KIRP](../dataset-cards/r-a3510377c80d8bd8.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-kirp/) |
| [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-lgg/) |
| [TCGA-LIHC](../dataset-cards/r-221efd96868c0a34.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-lihc/) |
| [TCGA-LUAD](../dataset-cards/r-510b207fdc689aa3.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-luad/) |
| [TCGA-LUSC](../dataset-cards/r-d122e2fc2f5b0dbf.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/) |
| [TCGA-OV](../dataset-cards/r-e33296b9a1d4905c.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-ov/) |
| [TCGA-OV-Radiogenomics](../dataset-cards/r-259663a5a1fab273.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-ov-radiogenomics/) |
| [TCGA-OV-Proteogenomics](../dataset-cards/r-e13b804d7115f94e.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-ov-proteogenomics/) |
| [TCGA-PRAD](../dataset-cards/r-971fe3345c44050f.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-prad/) |
| [TCGA-READ](../dataset-cards/r-ec08ecdb28afb55e.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-read/) |
| [TCGA-SARC](../dataset-cards/r-e02ca84db8c3e968.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-sarc/) |
| [TCGA-UCEC](../dataset-cards/r-a3831c8078bdcc2f.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-ucec/) |
| [CPTAC-CCRCC](../dataset-cards/r-1c78ccd94d52ddf2.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-ccrcc/) |
| [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) | pathology | partial | 11 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701687/) |
| [CPTAC-GBM](../dataset-cards/r-37e8d76849d14b98.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-gbm/) |
| [CPTAC-HNSCC](../dataset-cards/r-59ddd759ca809952.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-hnscc/) |
| [CPTAC-LSCC](../dataset-cards/r-ae4a89eeb373ae47.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [CPTAC-LUAD](../dataset-cards/r-f1f14f9dd0d63675.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-luad/) |
| [CPTAC-PDA](../dataset-cards/r-f7e0ebb3377cd778.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-f8083c5ac2414ce8.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CPTAC-UCEC](../dataset-cards/r-ed0c109614fa9e19.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-ucec/) |
| [CMB-CRC](../dataset-cards/r-5b5dadb3f0165dd4.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-GEC](../dataset-cards/r-79901dc929ab8554.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [CMB-LCA](../dataset-cards/r-f396338e698ca0f4.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [CMB-MEL](../dataset-cards/r-3864d07a1bcfb66d.md) | pathology | partial | 9 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CMB-MML](../dataset-cards/r-8c0fc47a4848b9d3.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-mml/) |
| [CMB-PCA](../dataset-cards/r-a19f0806c5ae12f7.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-pca/) |
| [National Lung Screening Trial (NLST)](../dataset-cards/r-50a88ba855f11a9a.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/nlst/) |
| [Lung-Fused-CT-Pathology](../dataset-cards/r-32677c53f7409ecf.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) |
| [National Lung Screening Trial (NLST) 2D-Pathology](../dataset-cards/r-a9e61c2f00389070.md) | pathology | partial | 6 | Primary tumor and control resources require separate counts. | [1](https://www.cancerimagingarchive.net/collection/nlst/) |
| [Prostate-MR-US-Biopsy](../dataset-cards/r-cd5984161b11c30d.md) | linked cohort | unresolved | 0 | Biopsy or prostatectomy context. No independent digital slide count established for this MRI release. | [1](https://www.cancerimagingarchive.net/collection/prostate-mri-us-biopsy/) |
| [TCGA-GBM-QI-Radiogenomics](../dataset-cards/r-122c585cc8473fe7.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-qi-radiogenomics/) |
| [TCGA-GBM-Radiogenomics](../dataset-cards/r-fc1023f7c3366e4b.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-gbm-radiogenomics/) |
| [TCGA-BRCA](../dataset-cards/r-92a8178c87046fb5.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-brca/) |
| [TCGA-CESC](../dataset-cards/r-5c34110eeda90d6d.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-cesc/) |
| [TCGA-Breast-Radiogenomics](../dataset-cards/r-b8905314f0903cd8.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-breast-radiogenomics/) |
| [BraTS-TCGA-GBM](../dataset-cards/r-e1007e75608c624f.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) |
| [BraTS-TCGA-LGG](../dataset-cards/r-850fdab39ba5d432.md) | excluded | excluded | 0 | Separate modality or scope. Clinical photography, ophthalmic microscopy and neuroimaging derivatives are outside the primary tissue and cytology inventory. | [1](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) |
| [TCGA-LGG-Mask](../dataset-cards/r-4f92b1645cde1316.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/analysis-result/tcga-lgg-mask/) |
| [ICDC-Glioma](../dataset-cards/r-7149849160332715.md) | mixed | unresolved | 0 | Canine glioma collection. 76 subjects with pathology versus 57 with radiology. The intersection is not inferred. | [1](https://www.cancerimagingarchive.net/collection/icdc-glioma/) |
| [UPENN-GBM](../dataset-cards/r-3180689183756e97.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/upenn-gbm/) |
| [TCGA-BLCA](../dataset-cards/r-958ca127756c8fab.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. The collection provides a tissue slide search link. | [1](https://www.cancerimagingarchive.net/collection/tcga-blca/) |
| [TCGA-HNSC](../dataset-cards/r-8c06ea0160237e9b.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. The collection provides a tissue slide search link. | [1](https://www.cancerimagingarchive.net/collection/tcga-hnsc/) |
| [TCGA-KIRP](../dataset-cards/r-3c9adf4288697be3.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-kirp/) |
| [TCGA-LIHC](../dataset-cards/r-32c933172111f8f1.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-lihc/) |
| [TCGA-LUSC](../dataset-cards/r-a85ce49c221d3cc3.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-lusc/) |
| [TCGA-PRAD](../dataset-cards/r-a821b16c4c86afa8.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-prad/) |
| [TCGA-UCEC](../dataset-cards/r-3f3ebd2fc29327fb.md) | linked cohort | unresolved | 0 | TCIA radiology or derived analysis. A TCGA project identifier does not prove that this download contains slides or that every subject has matching tissue. | [1](https://www.cancerimagingarchive.net/collection/tcga-ucec/) |
| [CPTAC-LSCC](../dataset-cards/r-f69661d44aa1e489.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-lscc/) |
| [CPTAC-LUAD](../dataset-cards/r-0520faa636cbb6ea.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-luad/) |
| [CPTAC-PDA](../dataset-cards/r-1e07f92ff325135c.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-a3839fd6b60e006c.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CPTAC-UCEC](../dataset-cards/r-bae9af2a8194a27e.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-ucec/) |
| [CMB-CRC](../dataset-cards/r-905f9c59450109bf.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-GEC](../dataset-cards/r-52092998783fa4c8.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-gec/) |
| [CMB-MEL](../dataset-cards/r-2dcffee0e51e10a0.md) | pathology | partial | 9 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [CMB-MML](../dataset-cards/r-76f525c170609a04.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-mml/) |
| [CMB-PCA](../dataset-cards/r-38e8863f5ed9e587.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-pca/) |
| [CPTAC-PDA](../dataset-cards/r-1ae1ebc12cda026b.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-pda/) |
| [CPTAC-SAR](../dataset-cards/r-704135b7ac9e2642.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-sar/) |
| [CPTAC-UCEC](../dataset-cards/r-f15203b3ac35329f.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cptac-ucec/) |
| [CMB-CRC](../dataset-cards/r-fbb7d88e92c2f7c5.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-crc/) |
| [CMB-LCA](../dataset-cards/r-0d8a2af2113048b6.md) | mixed | component_only | 0 | Collection-level pathology component. The imported modality may refer to a different subset. No slide totals transferred to the radiology view. | [1](https://www.cancerimagingarchive.net/collection/cmb-lca/) |
| [CMB-MEL](../dataset-cards/r-8c9ebddcff5f9693.md) | pathology | partial | 9 | Previous field evidence retained. | [1](https://www.cancerimagingarchive.net/collection/cmb-mel/) |
| [Prostate-MR-US-Biopsy](../dataset-cards/r-dce38389b6a88ff5.md) | linked cohort | unresolved | 0 | Biopsy or prostatectomy context. No independent digital slide count established for this MRI release. | [1](https://www.cancerimagingarchive.net/collection/prostate-mri-us-biopsy/) |
| [MitoEM](../dataset-cards/r-1ffb6b0390e5d7ae.md) | adjacent | partial | 6 | Research microscopy. | [1](https://mitoem.grand-challenge.org/) |
| [3D Platelet EM](../dataset-cards/r-a66134ebe5b3f18d.md) | adjacent | partial | 7 | Research microscopy. | [1](https://leapmanlab.github.io/dense-cell/) |
| [PCa Bx 3Dpathology](../dataset-cards/r-2f7251be01f32590.md) | pathology | partial | 18 | 50 patients studied with open-top light-sheet microscopy. H&E-like images and synthetic CK8 use twofold downsampling. Gland masks use fourfold downsampling. Online publication year and 2022 journal issue differ. | [1](https://www.cancerimagingarchive.net/collection/pca_bx_3dpathology/) [2](https://doi.org/10.1158/0008-5472.can-21-2843) |

## Reported partitions and annotation counts

Counts may overlap or disagree with a published total. Each row retains its original scope.

| Record | Scope | Unit | Count |
|---|---|---|---|
| [MoNuSeg](https://monuseg.grand-challenge.org/Data/) | Training | fields | 30 |
| [MoNuSeg](https://monuseg.grand-challenge.org/Data/) | Test | fields | 14 |
| [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) | Training | patients | 100 |
| [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) | Test | patients | 100 |
| [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) | All patients | slides | 1000 |
| [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) | Detailed lesion contours | slides | 50 |
| [BCI](https://bci.grand-challenge.org/) | Training | pairs | 3896 |
| [BCI](https://bci.grand-challenge.org/) | Test | pairs | 977 |
| [WSSS4LUAD](https://wsss4luad.grand-challenge.org) | Training | patches | 10091 |
| [WSSS4LUAD](https://wsss4luad.grand-challenge.org) | Validation | patches | 40 |
| [WSSS4LUAD](https://wsss4luad.grand-challenge.org) | Test | patches | 80 |
| [BreakHis (40x)](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) | 40x benign | images | 652 |
| [BreakHis (40x)](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) | 40x malignant | images | 1370 |
| [BreakHis (40x)](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) | 40x reported total | images | 1995 |
| [SN-AM](https://www.cancerimagingarchive.net/collection/sn-am/) | B-ALL | images | 90 |
| [SN-AM](https://www.cancerimagingarchive.net/collection/sn-am/) | Multiple myeloma | images | 100 |
| [Ovarian Bevacizumab Response](https://www.cancerimagingarchive.net/collection/ovarian-bevacizumab-response/) | Study description | slides | 288 |
| [DLBCL-Morphology](https://www.cancerimagingarchive.net/collection/dlbcl-morphology/) | Tissue microarray | TMA scans | 42 |
| [DLBCL-Morphology](https://www.cancerimagingarchive.net/collection/dlbcl-morphology/) | Tissue microarray | cases | 209 |
| [DLBCL-Morphology](https://www.cancerimagingarchive.net/collection/dlbcl-morphology/) | Whole-slide series | cases | 149 |
| [C-NMC 2019](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) | Training | cell images | 10661 |
| [C-NMC 2019](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) | Preliminary test | cell images | 1867 |
| [C-NMC 2019](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) | Final test | cell images | 2586 |
| [Osteosarcoma Tumor Assessment](https://www.cancerimagingarchive.net/collection/osteosarcoma-tumor-assessment/) | Non-tumor | tiles | 536 |
| [Osteosarcoma Tumor Assessment](https://www.cancerimagingarchive.net/collection/osteosarcoma-tumor-assessment/) | Necrosis | tiles | 263 |
| [Osteosarcoma Tumor Assessment](https://www.cancerimagingarchive.net/collection/osteosarcoma-tumor-assessment/) | Viable tumor | tiles | 345 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Normal | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Benign | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | In situ carcinoma | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Invasive carcinoma | images | 100 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | Negative | stacks | 16 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | LSIL | stacks | 46 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | HSIL | stacks | 31 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | Negative | points | 238 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | LSIL | points | 1536 |
| [Cervix93 Cytology](https://github.com/parham-ap/cytology_dataset) | HSIL | points | 931 |
| [MHSMA](https://github.com/soroushj/mhsma-dataset) | Training | images | 1000 |
| [MHSMA](https://github.com/soroushj/mhsma-dataset) | Validation | images | 240 |
| [MHSMA](https://github.com/soroushj/mhsma-dataset) | Test | images | 300 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Normal | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Benign | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | In situ carcinoma | images | 100 |
| [ICIAR 2018 (Microscopy)](https://iciar2018-challenge.grand-challenge.org/Dataset/) | Invasive carcinoma | images | 100 |

## Pathology download rows by distinct TCIA source

| Collection view | Subjects | Images | Licence | Access | Caveat |
|---|---|---|---|---|---|
| [National Lung Screening Trial (NLST) 2D-Pathology](https://www.cancerimagingarchive.net/collection/nlst/) | 451 | 1225 | CC BY 4.0 | Public |  |
| [CMB-CRC](https://www.cancerimagingarchive.net/collection/cmb-crc/) | 102 | 206 | CC BY 4.0 | Public |  |
| [CMB-GEC](https://www.cancerimagingarchive.net/collection/cmb-gec/) | 26 | 32 | CC BY 4.0 | Public |  |
| [CMB-MEL](https://www.cancerimagingarchive.net/collection/cmb-mel/) | 61 | 143 | CC BY 4.0 | Public |  |
| [CMB-MML](https://www.cancerimagingarchive.net/collection/cmb-mml/) | 177 | 1071 | CC BY 4.0 | Public |  |
| [CMB-PCA](https://www.cancerimagingarchive.net/collection/cmb-pca/) | 76 | 93 | CC BY 4.0 | Public |  |
| [CPTAC-LSCC](https://www.cancerimagingarchive.net/collection/cptac-lscc/) | 212 | 1081 | CC BY 4.0 | Public |  |
| [Lung-Fused-CT-Pathology](https://www.cancerimagingarchive.net/collection/lung-fused-ct-pathology/) | 6 | 25 | CC BY 3.0 | Public |  |
| [CMB-LCA](https://www.cancerimagingarchive.net/collection/cmb-lca/) | 207 | 316 | CC BY 4.0 | Public |  |
| [Prostate Fused-MRI-Pathology](https://www.cancerimagingarchive.net/collection/prostate-fused-mri-pathology/) | 16 | 114 | CC BY 3.0 | Public |  |
| [SLN-Breast](https://www.cancerimagingarchive.net/collection/sln-breast/) | 78 | 130 | CC BY 3.0 | Public |  |
| [Bone Marrow Cytomorphology](https://www.cancerimagingarchive.net/collection/bone-marrow-cytomorphology_mll_helmholtz_fraunhofer/) | 945 | 171375 | CC BY 4.0 | Public |  |
| [HNSCC-mIF-mIHC](https://www.cancerimagingarchive.net/collection/hnscc-mif-mihc-comparison/) | 8 | 3216 | CC BY 4.0 | Public |  |
| [SN-AM](https://www.cancerimagingarchive.net/collection/sn-am/) | 16 | 190 | CC BY 3.0 | Public | Slide download lists 16 subjects and 60 studies. Collection header lists 60 subjects. |
| [Ovarian Bevacizumab Response](https://www.cancerimagingarchive.net/collection/ovarian-bevacizumab-response/) | 78 | 285 | CC BY 4.0 | Public | Narrative describes 288 slides. |
| [CPTAC-COAD](https://www.cancerimagingarchive.net/collection/cptac-coad/) | 106 | 373 | CC BY 4.0 | Public |  |
| [Hungarian-Colorectal-Screening](https://www.cancerimagingarchive.net/collection/hungarian-colorectal-screening/) | 200 | 200 | CC BY 4.0 | Public |  |
| [DLBCL-Morphology](https://www.cancerimagingarchive.net/collection/dlbcl-morphology/) | 209 | 246 | CC BY-NC 4.0 | Public |  |
| [CPTAC-OV](https://www.cancerimagingarchive.net/collection/cptac-ov/) | 102 | 222 | CC BY 4.0 | Public |  |
| [CODEX imaging of HCC](https://www.cancerimagingarchive.net/collection/codex-imaging-of-hcc/) | 15 | 646 | CC BY 4.0 | Public |  |
| [CPTAC-BRCA](https://www.cancerimagingarchive.net/collection/cptac-brca/) | 134 | 642 | CC BY 4.0 | Public |  |
| [AML-Cytomorphology_LMU](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_lmu/) | 200 | 18365 | CC BY 3.0 | Public |  |
| [MiMM_SBILab](https://www.cancerimagingarchive.net/collection/mimm_sbilab/) | 5 | 85 | CC BY 3.0 | Public |  |
| [C-NMC 2019](https://www.cancerimagingarchive.net/collection/c-nmc-2019/) | 118 | 15135 | CC BY 3.0 | Public | Split text totals 15114 cell images. Download table differs. |
| [CPTAC-AML](https://www.cancerimagingarchive.net/collection/cptac-aml/) | 180 | 273 | CC BY 4.0 | Public |  |
| [CATCH](https://www.cancerimagingarchive.net/collection/catch/) | 282 | 350 | CC BY 4.0 | Public |  |
| [NADT-Prostate](https://www.cancerimagingarchive.net/collection/nadt-prostate/) | 37 | 1401 | CC BY 4.0 | Public |  |
| [HER2 tumor ROIs](https://www.cancerimagingarchive.net/collection/her2-tumor-rois/) | 273 | 273 | CC BY 4.0 | Public |  |
| [CRC_FFPE-CODEX_CellNeighs](https://www.cancerimagingarchive.net/collection/crc_ffpe-codex_cellneighs/) | 35 | 200 | CC BY 4.0 | Public |  |
| [Post-NAT-BRCA](https://www.cancerimagingarchive.net/collection/post-nat-brca/) | 54 | 96 | CC BY 3.0 | Public |  |
| [Osteosarcoma Tumor Assessment](https://www.cancerimagingarchive.net/collection/osteosarcoma-tumor-assessment/) | 4 | 1144 | CC BY 3.0 | Public |  |
| [CPTAC-CCRCC](https://www.cancerimagingarchive.net/collection/cptac-ccrcc/) | 222 | 783 | CC BY 4.0 | Public |  |
| [CPTAC-CM](https://www.cancerimagingarchive.net/collection/cptac-cm/) | 182 | 777 | CC BY 4.0 | Public |  |
| [CPTAC-GBM](https://www.cancerimagingarchive.net/collection/cptac-gbm/) | 200 | 533 | CC BY 4.0 | Public |  |
| [CPTAC-HNSCC](https://www.cancerimagingarchive.net/collection/cptac-hnscc/) | 112 | 390 | CC BY 4.0 | Public |  |
| [CPTAC-LUAD](https://www.cancerimagingarchive.net/collection/cptac-luad/) | 243 | 1137 | CC BY 4.0 | Public |  |
| [CPTAC-PDA](https://www.cancerimagingarchive.net/collection/cptac-pda/) | 168 | 557 | CC BY 4.0 | Public |  |
| [CPTAC-SAR](https://www.cancerimagingarchive.net/collection/cptac-sar/) | 177 | 695 | CC BY 4.0 | Public |  |
| [CPTAC-UCEC](https://www.cancerimagingarchive.net/collection/cptac-ucec/) | 250 | 887 | CC BY 4.0 | Public |  |
| [UPENN-GBM](https://www.cancerimagingarchive.net/collection/upenn-gbm/) | 34 | 71 | CC BY 4.0 | Public |  |
| [PCa Bx 3Dpathology](https://www.cancerimagingarchive.net/collection/pca_bx_3dpathology/) | 50 | 118 | CC BY 4.0 | Public |  |
