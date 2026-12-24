# Abdominal CT and the reuse of clinical observations

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/abdomen.json) · [GRAPHML](../../data/exports/evolution/abdomen.graphml) · [SVG](../../assets/figures/evolution/abdomen.svg) · [PDF](../../assets/figures/evolution/abdomen.pdf) · [HTML](../../assets/figures/evolution/abdomen.html)

The Decathlon documents patient overlap with LiTS [ZC](https://arxiv.org/pdf/2106.05735). AbdomenCT-1K added organ contours to a pool drawn from several earlier tasks [ZE](https://hdl.handle.net/10754/665793#page=7). FLARE evaluated the cost of inference as well as segmentation quality [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md). The KiTS identifier map [ZK](https://kits-challenge.org/kits23/) shows how an earlier test partition became available for training. AMOS-MM expands the question from anatomical delineation to language grounded in imaging [ZM](https://zenodo.org/records/10992155).

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2015 | Archive v1 | [NIH Pancreas](../../dataset-cards/r-1da80a4b0c3ec020.md) | Pancreas imaging | [ZD](https://www.cancerimagingarchive.net/collection/pancreas-ct/) |
| 2017 | Study or challenge edition | [LiTS](../../dataset-cards/r-3cd268e9762c791b.md) | Liver imaging | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) |
| 2019 | Study or challenge edition | [KiTS19](../../dataset-cards/r-1515c2195ec2c03b.md) | Kidney imaging | [ZI](https://arxiv.org/abs/1904.00445) |
| 2020 | Study or challenge edition | [CT-ORG](../../dataset-cards/r-d7d4ddf2002ff168.md) | Abdomen imaging | [ZV](https://www.cancerimagingarchive.net/collection/ct-org/) |
| 2020 | Study or challenge edition | [AbdomenCT-1K](../../dataset-cards/r-f42afee4a8243029.md) | Abdomen imaging | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| 2021 | Study or challenge edition | [BTCV research subset](../../dataset-cards/r-6cc77189496164a5.md) | Abdomen imaging | [ZA](https://arxiv.org/pdf/2103.10504) |
| 2021 | Study or challenge edition | [MSD Liver](../../dataset-cards/r-b1390c95a282393b.md) | Liver imaging | [ZC](https://arxiv.org/pdf/2106.05735) |
| 2021 | Study or challenge edition | [FLARE21](../../dataset-cards/r-52a42cd843f3c584.md) | Abdomen imaging | [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) [ZU](https://flare.grand-challenge.org/Data/) |
| 2021 | Study or challenge edition | [MSD Pancreas](../../dataset-cards/r-a3f65060c57e1860.md) | Pancreas imaging | [ZG](https://arxiv.org/pdf/2106.05735) |
| 2021 | Study or challenge edition | [MSD Spleen](../../dataset-cards/r-e020c88026b4f715.md) | Spleen imaging | [ZH](https://arxiv.org/pdf/2106.05735) |
| 2021 | Study or challenge edition | [KiTS21](../../dataset-cards/r-59fa5fa3abf1cb2f.md) | Kidney imaging | [ZJ](https://github.com/neheller/kits21) |
| 2021 | Study or challenge edition | [WORD](../../dataset-cards/r-60777b866ace05e7.md) | Abdomen imaging | [ZR](https://arxiv.org/abs/2111.02403) |
| 2021 | Study or challenge edition | [MSD Vessels](../../dataset-cards/r-eabf170b18932411.md) | Liver imaging | [ZS](https://arxiv.org/pdf/2106.05735) |
| 2021 | Study or challenge edition | [MSD Colon](../../dataset-cards/r-9c830a93834f354b.md) | Colon imaging | [ZT](https://arxiv.org/pdf/2106.05735) |
| 2022 | Study or challenge edition | [AMOS](../../dataset-cards/r-ef8eca9ffb5a4bed.md) | Abdomen imaging | [ZL](https://arxiv.org/abs/2206.08023) |
| 2022 | Study or challenge edition | [FLARE22](../../dataset-cards/r-6d500f4558304150.md) | Abdomen imaging | [ZP](https://github.com/JunMa11/FLARE/blob/main/README.md) |
| 2023 | Study or challenge edition | [KiTS23](../../dataset-cards/r-763546dd3733edab.md) | Kidney imaging | [ZK](https://kits-challenge.org/kits23/) |
| 2023 | Study or challenge edition | [FLARE23](../../dataset-cards/r-db76f69c2c6a55ce.md) | Abdomen imaging | [ZQ](https://codalab.lisn.upsaclay.fr/competitions/12239) |
| 2024 | Study or challenge edition | [RAOS](../../dataset-cards/r-20822f2ed9f03764.md) | Abdomen imaging | [ZW](https://github.com/Luoxd1996/RAOS) |
| 2024 | Study or challenge edition | [AMOS-MM](../../dataset-cards/r-b7a00151d932b583.md) | Abdomen imaging | [ZM](https://zenodo.org/records/10992155) |
| 2024 | Study or challenge edition | [AbdomenAtlas](../../dataset-cards/r-b5f5bdc092e283a5.md) | Abdomen imaging | [ZN](https://pubmed.ncbi.nlm.nih.gov/39116766/) [ZO](https://github.com/MrGiovanni/SuPreM) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/abdomen.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E75 | LiTS → CT-ORG | derivation | CT-ORG identifies LiTS as a source for additional organ masks. | [ZV](https://www.cancerimagingarchive.net/collection/ct-org/) |
| E76 | WORD → RAOS | derivation | The overlap list identifies WORD cases extended from 16 to 19 structures. | [ZW](https://github.com/Luoxd1996/RAOS) |
| E77 | LiTS → MSD Liver | derivation | The authors identify a subset of LiTS patients. The full scan intersection is unknown. | [ZC](https://arxiv.org/pdf/2106.05735) |
| E78 | KiTS19 → KiTS21 | derivation | Cases 0 through 299 become training data with multiple delineations [ZJ]. | [ZK](https://kits-challenge.org/kits23/) [ZJ](https://github.com/neheller/kits21) |
| E79 | KiTS21 → KiTS23 | derivation | Training retains cases 0 through 299. Additional cases extend the benchmark. | [ZK](https://kits-challenge.org/kits23/) |
| E80 | AMOS → AMOS-MM | derivation | The challenge adds reporting and question answering to the AMOS programme. | [ZM](https://zenodo.org/records/10992155) |
| E81 | LiTS → AbdomenCT-1K | derivation | The authors name this source in the four-organ pool. | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| E82 | KiTS19 → AbdomenCT-1K | derivation | The authors name this source in the four-organ pool. | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| E83 | MSD Pancreas → AbdomenCT-1K | derivation | The authors name this source in the four-organ pool. | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| E84 | MSD Spleen → AbdomenCT-1K | derivation | The authors name this source in the four-organ pool. | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| E85 | MSD Liver → FLARE21 | derivation | The challenge lists this source among its adapted datasets. | [ZU](https://flare.grand-challenge.org/Data/) |
| E86 | NIH Pancreas → FLARE21 | derivation | The challenge lists this source among its adapted datasets. | [ZU](https://flare.grand-challenge.org/Data/) |
| E87 | MSD Spleen → FLARE21 | derivation | The challenge lists this source among its adapted datasets. | [ZU](https://flare.grand-challenge.org/Data/) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| NIH Pancreas | Pancreas CT volume | Crops 25 and 70 duplicate case 2. Archive summary and current files differ. | [ZD](https://www.cancerimagingarchive.net/collection/pancreas-ct/) |
| LiTS | Liver CT volume | Online publication 2022, print 2023. Seven sites. Both targets share scans. Original catalogue URL retained for version checks. | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) |
| KiTS19 | Kidney CT volume | 210 Public development, 90 Held out | [ZI](https://arxiv.org/abs/1904.00445) |
| CT-ORG | Abdomen/Chest CT volume | Mixed coverage. Some images originate in LiTS. | [ZV](https://www.cancerimagingarchive.net/collection/ct-org/) |
| AbdomenCT-1K | Abdomen CT volume | 201 LiTS, 300 KiTS, 61 MSD spleen, 420 MSD pancreas, 80 NIH, 50 Nanjing | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| BTCV research subset | Abdomen CT volume | UNETR documents a 30-subject research subset. Synapse did not expose a full manifest. Original catalogue URL retained for version checks. | [ZA](https://arxiv.org/pdf/2103.10504) |
| MSD Liver | Liver CT volume | Decathlon preprint.  | [ZC](https://arxiv.org/pdf/2106.05735) |
| FLARE21 | Abdomen CT volume | 511 volumes | [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) [ZU](https://flare.grand-challenge.org/Data/) |
| MSD Pancreas | Pancreas CT volume | Decathlon preprint. The published split 282 + 139 differs from the stated 420 volumes. Reconciliation pending. | [ZG](https://arxiv.org/pdf/2106.05735) |
| MSD Spleen | Spleen CT volume | Decathlon preprint.  | [ZH](https://arxiv.org/pdf/2106.05735) |
| KiTS21 | Kidney CT volume | 300 Training IDs 00000 through 00299 | [ZJ](https://github.com/neheller/kits21) |
| WORD | Abdomen CT volume | 30495 Across 150 volumes | [ZR](https://arxiv.org/abs/2111.02403) |
| MSD Vessels | Liver CT volume | Decathlon preprint.  | [ZS](https://arxiv.org/pdf/2106.05735) |
| MSD Colon | Colon CT volume | Decathlon preprint.  | [ZT](https://arxiv.org/pdf/2106.05735) |
| AMOS | Abdomen CT/MRI volume |  Original catalogue URL retained for version checks. | [ZL](https://arxiv.org/abs/2206.08023) |
| FLARE22 | Abdomen CT volume | 50 Labelled training, 2000 Unlabelled training | [ZP](https://github.com/JunMa11/FLARE/blob/main/README.md) |
| KiTS23 | Kidney CT volume | 599 Full challenge, 489 Training, 110 Test | [ZK](https://kits-challenge.org/kits23/) |
| FLARE23 | Abdomen CT volume | 4000 Training, 2200 Partial labels, 1800 Unlabelled | [ZQ](https://codalab.lisn.upsaclay.fr/competitions/12239) |
| RAOS | Abdomen CT/MRI volume | 413 Clinical CT component | [ZW](https://github.com/Luoxd1996/RAOS) |
| AMOS-MM | Abdomen Medical imaging volume | Challenge design. The complete modality breakdown and released payload require confirmation. | [ZM](https://zenodo.org/records/10992155) |
| AbdomenAtlas | Abdomen CT volume | Unversioned import. Paper and public distribution use different denominators. | [ZN](https://pubmed.ncbi.nlm.nih.gov/39116766/) [ZO](https://github.com/MrGiovanni/SuPreM) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| NIH Pancreas | Pancreatic masks | [ZD](https://www.cancerimagingarchive.net/collection/pancreas-ct/) |
| LiTS | Liver and lesion masks | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) |
| KiTS19 | Kidney and tumour masks | [ZI](https://arxiv.org/abs/1904.00445) |
| CT-ORG | Liver, kidneys, bladder, lungs and bones with brain on a subset | [ZV](https://www.cancerimagingarchive.net/collection/ct-org/) |
| AbdomenCT-1K | Four organ masks | [ZE](https://hdl.handle.net/10754/665793#page=7) |
| BTCV research subset | 13 organ masks | [ZA](https://arxiv.org/pdf/2103.10504) |
| MSD Liver | Liver and tumour masks | [ZC](https://arxiv.org/pdf/2106.05735) |
| FLARE21 | Four organ masks | [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) [ZU](https://flare.grand-challenge.org/Data/) |
| MSD Pancreas | Pancreas and mass masks | [ZG](https://arxiv.org/pdf/2106.05735) |
| MSD Spleen | Spleen masks | [ZH](https://arxiv.org/pdf/2106.05735) |
| KiTS21 | Multiple delineations per instance | [ZJ](https://github.com/neheller/kits21) |
| WORD | 16 organ masks | [ZR](https://arxiv.org/abs/2111.02403) |
| MSD Vessels | Hepatic vessels and tumour masks | [ZS](https://arxiv.org/pdf/2106.05735) |
| MSD Colon | Primary colon tumour masks | [ZT](https://arxiv.org/pdf/2106.05735) |
| AMOS | 15 organ masks | [ZL](https://arxiv.org/abs/2206.08023) |
| FLARE22 | 13 organ masks | [ZP](https://github.com/JunMa11/FLARE/blob/main/README.md) |
| KiTS23 | Kidney, tumour and cyst labels | [ZK](https://kits-challenge.org/kits23/) |
| FLARE23 | Organ and pan-cancer segmentation labels | [ZQ](https://codalab.lisn.upsaclay.fr/competitions/12239) |
| RAOS | 19 organ annotations | [ZW](https://github.com/Luoxd1996/RAOS) |
| AMOS-MM | Descriptions and question answers | [ZM](https://zenodo.org/records/10992155) |
| AbdomenAtlas | Anatomical masks | [ZN](https://pubmed.ncbi.nlm.nih.gov/39116766/) [ZO](https://github.com/MrGiovanni/SuPreM) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| LiTS → CT-ORG | Liver segmentation, Tumour segmentation | Segmentation | Liver, kidneys, bladder, lungs and bones with brain on a subset | Annotation enrichment, Dataset combination | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) [ZV](https://www.cancerimagingarchive.net/collection/ct-org/) |
| WORD → RAOS | Segmentation | Segmentation | 19 organ annotations | Annotation enrichment, Dataset expansion | [ZR](https://arxiv.org/abs/2111.02403) [ZW](https://github.com/Luoxd1996/RAOS) |
| LiTS → MSD Liver | Liver segmentation, Tumour segmentation | Segmentation | Liver and tumour masks | Benchmark construction | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) [ZC](https://arxiv.org/pdf/2106.05735) |
| KiTS19 → KiTS21 | Kidney segmentation, Tumour segmentation | Segmentation | Multiple delineations per instance | Re-annotation, Annotation enrichment | [ZI](https://arxiv.org/abs/1904.00445) [ZK](https://kits-challenge.org/kits23/) [ZJ](https://github.com/neheller/kits21) |
| KiTS21 → KiTS23 | Segmentation | Segmentation | Kidney, tumour and cyst labels | Dataset expansion, Benchmark construction | [ZJ](https://github.com/neheller/kits21) [ZK](https://kits-challenge.org/kits23/) |
| AMOS → AMOS-MM | Segmentation | Report generation, Visual question answering | Descriptions and question answers | Dataset expansion, Annotation enrichment, Task reformulation, Multimodal integration | [ZL](https://arxiv.org/abs/2206.08023) [ZM](https://zenodo.org/records/10992155) |
| LiTS → AbdomenCT-1K | Liver segmentation, Tumour segmentation | Segmentation | Four organ masks | Annotation enrichment, Dataset combination | [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) [ZE](https://hdl.handle.net/10754/665793#page=7) |
| KiTS19 → AbdomenCT-1K | Kidney segmentation, Tumour segmentation | Segmentation | Four organ masks | Annotation enrichment, Dataset combination | [ZI](https://arxiv.org/abs/1904.00445) [ZE](https://hdl.handle.net/10754/665793#page=7) |
| MSD Pancreas → AbdomenCT-1K | Segmentation | Segmentation | Four organ masks | Annotation enrichment, Dataset combination | [ZG](https://arxiv.org/pdf/2106.05735) [ZE](https://hdl.handle.net/10754/665793#page=7) |
| MSD Spleen → AbdomenCT-1K | Segmentation | Segmentation | Four organ masks | Annotation enrichment, Dataset combination | [ZH](https://arxiv.org/pdf/2106.05735) [ZE](https://hdl.handle.net/10754/665793#page=7) |
| MSD Liver → FLARE21 | Segmentation | Organ segmentation | Four organ masks | Dataset combination, Benchmark construction | [ZC](https://arxiv.org/pdf/2106.05735) [ZU](https://flare.grand-challenge.org/Data/) [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) |
| NIH Pancreas → FLARE21 | Segmentation | Organ segmentation | Four organ masks | Dataset combination, Benchmark construction | [ZD](https://www.cancerimagingarchive.net/collection/pancreas-ct/) [ZU](https://flare.grand-challenge.org/Data/) [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) |
| MSD Spleen → FLARE21 | Segmentation | Organ segmentation | Four organ masks | Dataset combination, Benchmark construction | [ZH](https://arxiv.org/pdf/2106.05735) [ZU](https://flare.grand-challenge.org/Data/) [ZF](https://github.com/JunMa11/FLARE/blob/main/README.md) |

## Unresolved relationships

- Which exact scans are shared by the two liver releases [ZB](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) [ZC](https://arxiv.org/pdf/2106.05735)?
- How do the 20,460 volumes in the publication map to the 9,262 in distribution 1.1 [ZN](https://pubmed.ncbi.nlm.nih.gov/39116766/) [ZO](https://github.com/MrGiovanni/SuPreM)?
- Which AMOS identifiers persist in the expanded challenge [ZL](https://arxiv.org/abs/2206.08023) [ZM](https://zenodo.org/records/10992155)?

## Source register

- ZA · [BTCV research subset](https://arxiv.org/pdf/2103.10504)
- ZB · [LiTS](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/)
- ZC · [MSD Liver](https://arxiv.org/pdf/2106.05735)
- ZD · [NIH Pancreas](https://www.cancerimagingarchive.net/collection/pancreas-ct/)
- ZE · [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7)
- ZF · [FLARE21](https://github.com/JunMa11/FLARE/blob/main/README.md)
- ZG · [MSD Pancreas](https://arxiv.org/pdf/2106.05735)
- ZH · [MSD Spleen](https://arxiv.org/pdf/2106.05735)
- ZI · [KiTS19](https://arxiv.org/abs/1904.00445)
- ZJ · [KiTS21](https://github.com/neheller/kits21)
- ZK · [KiTS23](https://kits-challenge.org/kits23/)
- ZL · [AMOS](https://arxiv.org/abs/2206.08023)
- ZM · [AMOS-MM](https://zenodo.org/records/10992155)
- ZN · [AbdomenAtlas](https://pubmed.ncbi.nlm.nih.gov/39116766/)
- ZO · [SuPreM distribution](https://github.com/MrGiovanni/SuPreM)
- ZP · [FLARE22](https://github.com/JunMa11/FLARE/blob/main/README.md)
- ZQ · [FLARE23](https://codalab.lisn.upsaclay.fr/competitions/12239)
- ZR · [WORD](https://arxiv.org/abs/2111.02403)
- ZS · [MSD Vessels](https://arxiv.org/pdf/2106.05735)
- ZT · [MSD Colon](https://arxiv.org/pdf/2106.05735)
- ZU · [FLARE21 data sources](https://flare.grand-challenge.org/Data/)
- ZV · [CT-ORG](https://www.cancerimagingarchive.net/collection/ct-org/)
- ZW · [RAOS](https://github.com/Luoxd1996/RAOS)
