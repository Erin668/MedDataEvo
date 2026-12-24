# Abdominal CT and the changing unit of supervision

[Verification register](abdominal_ct_verification_report.md) · [Chronology and directed graph](evolution/abdomen.md) · [Comparative frequencies](evolution/README.md)

## When a scan enters a second benchmark

[UNETR](https://arxiv.org/pdf/2103.10504) reports a BTCV experiment with 30 subjects and 13 anatomical targets. This count describes the study population. The complete Synapse manifest remains unresolved. The [LiTS investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC10631490/) evaluated organ and lesion masks on the same 131 training and 70 test volumes. The [Decathlon authors](https://arxiv.org/pdf/2106.05735) report that their liver task contains a subset of LiTS patients. Equal totals of 201 volumes alone cannot establish identical membership. The pancreas task also reports 420 volumes alongside partitions of 282 and 139. The discrepancy remains open.

The [NIH archive](https://www.cancerimagingarchive.net/collection/pancreas-ct/) records the removal of two crops of case 2. [AbdomenCT-1K](https://hdl.handle.net/10754/665793#page=7) includes 80 NIH cases alongside 201 LiTS, 300 KiTS, 61 spleen and 420 pancreas cases from the Decathlon and 50 Nanjing cases. These components account for 1,112 inputs. Training on this pool and testing on its sources requires an explicit overlap audit. The graph displays selected paths. The [inventory lineage](../data/exports/abdominal_ct_lineage.jsonl) also records direct source links.

## Changes in supervision

| Resource | Observations and labels | Evaluation consequence |
|---|---|---|
| [KiTS19](https://arxiv.org/abs/1904.00445), [KiTS21](https://github.com/neheller/kits21), [KiTS23](https://kits-challenge.org/kits23/) | Earlier kidney and tumour masks gained multiple delineations. The later protocol distinguishes cysts. | Cases 210–299 moved from the 2019 test set to later training pools. A model exposed to those identifiers cannot provide an independent retrospective test on them. |
| [FLARE](https://github.com/JunMa11/FLARE/blob/main/README.md) | The 2021 competition measured segmentation quality and resource use. [2022](https://flare22.grand-challenge.org/Dataset/) provided 50 labelled and 2,000 unlabelled training cases. [2023](https://codalab.lisn.upsaclay.fr/competitions/12239) included 2,200 partially labelled and 1,800 unlabelled training volumes. | A missing target can reflect the labelling protocol. Treating it as background can introduce systematic errors. |
| [AMOS](https://arxiv.org/abs/2206.08023) and [AMOS-MM](https://zenodo.org/records/10992155) | The original 500 CT and 100 MRI scans carry 15 organ labels. The later challenge describes 2,300 cases with text and region supervision. | Reporting and visual question answering require grounding in anatomy. The design document does not establish the number of inherited CT examinations. |
| [AbdomenAtlas paper](https://pubmed.ncbi.nlm.nih.gov/39116766/) and [SuPreM distribution](https://github.com/MrGiovanni/SuPreM) | The publication describes 20,460 volumes. Version 1.1 lists 9,262 volumes and 25 anatomical classes. | Counts require a named edition. The intersection requires an identifier manifest. |

## Historical interpretation

The sources document three distinct changes. Reannotation extends the structures visible to a learner on existing examinations. Combining datasets increases heterogeneity while preserving dependencies between benchmarks. Adding reports changes both the output and the clinical context available for evaluation. Chronology alone supplies no evidence of patient reuse. The accompanying frequencies describe the selected graph and exclude unconfirmed links.

## Auditing inherited examinations

[CT-ORG](https://www.cancerimagingarchive.net/collection/ct-org/) adds masks across anatomical regions to a collection that includes LiTS images. [RAOS](https://github.com/Luoxd1996/RAOS) extends the labelling of some [WORD](https://arxiv.org/abs/2111.02403) cases from 16 to 19 classes. Its overlap_with_word.csv file allows evaluation groups to check patient membership before partitioning. The number of added classes describes supervision. It does not determine how many independent patients entered the later release.
