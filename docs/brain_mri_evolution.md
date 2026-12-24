# Brain MRI and the changing unit of observation

[Review register](brain_mri_verification_report.md) · [Timeline, supervision tables and directed graph](evolution/brain.md) · [Interactive graph](../assets/figures/evolution/brain.html) · [Source-specific lineage](../data/exports/brain_mri_lineage.jsonl)

## Scope and method

The unit of comparison is a documented change in the observation, its representation or its supervision. A challenge year identifies an edition. A study start, a publication and a repository version date answer different historical questions. The graph dates these events separately and leaves undated resources at the end. Its edges describe documented reuse at the indicated scope. A protocol edge records a design decision. It cannot establish actual delivery of held-out cases.

## Tumour imaging and the provenance of a reference standard

The [BraTS organisers](https://www.med.upenn.edu/cbica/brats2020/data.html) describe a discontinuity in supervision. Earlier expert annotations from 2012 and 2013 were used again in the later series. For 2014–2016 the source pool included postoperative scans and annotations combined algorithm predictions. Subsequent curation identified preoperative cases in TCGA. The [GBM](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) and [LGG](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) analyses paired registered scans with corrected contours and regional features. Their 135 and 108 subjects describe selections from larger collections.

The [DICOM conversion](https://www.cancerimagingarchive.net/analysis-result/dicom-glioma-seg/) returned labels to individual patient coordinates. It documents 167 subjects. Spatial resampling can change the array even when the source contour is shared. A leakage audit should therefore compare source identifiers and transforms before comparing pixel hashes. The [Decathlon](https://arxiv.org/pdf/2106.05735) independently reports use of subsets from 2016 and 2017. These statements concern different targets and do not justify an uninterrupted chain of annual releases.

| Edition or track | Sample and supervision | Evaluation consequence |
|---|---|---|
| [2018](https://www.med.upenn.edu/cbica/brats2018/tasks.html) | MRI with regional masks or linked survival | Separate delineation from case-level prognosis |
| [2019](https://www.med.upenn.edu/cbica/brats2019/tasks.html) and [2020](https://www.med.upenn.edu/cbica/brats2020/tasks.html) | Predicted uncertainty accompanies a segmentation | A confidence map is a submission. The task does not establish another patient cohort |
| [2021](https://arxiv.org/abs/2107.02314) | Multiparametric MRI with tumour subregions or MGMT status | Molecular classification needs a distinct target and eligibility check |
| [2022 protocol](https://zenodo.org/records/6362180) | Earlier training material and proposed external evaluations | Separate planned transfer experiments from confirmed case counts |
| [2023 paediatric track](https://arxiv.org/pdf/2305.17033) | Paediatric structural MRI with tumour annotations | Track-specific evidence cannot describe the complete edition |

## Ageing cohorts and prospective evaluation

[ADNI](https://adni.loni.usc.edu/about/) began in 2004 to characterise disease progression. Its [MRI protocols](https://adni.loni.usc.edu/data-samples/adni-data/neuroimaging/mri/) vary by phase. The [TADPOLE design](https://arxiv.org/pdf/1805.03909) distinguishes 1,667 historical training participants from the two 896-person input views. One view preserves visit history and the other limits it. Summing the columns would count alternative presentations of participants. The [results paper](https://arxiv.org/abs/2001.09016) explains that outcomes were acquired after forecasting. The historical inputs were reused while follow-up supplied new observations. A model evaluated retrospectively needs a feature cutoff for each participant.

[OASIS-1](https://pubmed.ncbi.nlm.nih.gov/17714011/) includes repeated acquisitions within a visit. [OASIS-2](https://pubmed.ncbi.nlm.nih.gov/19929323/) spans 373 sessions in 150 people. [OASIS-3](https://sites.wustl.edu/oasisbrains/home/oasis-3/) reports 2,842 MR sessions and separately describes PET. The [2019 preprint](https://www.medrxiv.org/content/10.1101/2019.12.13.19014902v1.full.pdf#page=19) reported 2,168 MR sessions and 1,912 segmentations passing quality control. The numerical difference between snapshots cannot establish how many participants were newly enrolled. Session counts cannot establish which scans were paired. The public participant total differs by one from the sum of the two reported subgroups. We retain the headline value with this discrepancy flagged.

The [Mindboggle study](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2012.00171/full) identifies 20 OASIS reliability subjects and five participants scanned specifically for the project. It illustrates how reuse, new acquisitions and cortical labelling can coexist. [Learn2Reg](https://arxiv.org/pdf/2112.04489) instead formed a registration benchmark from 416 cross-sectional OASIS scans. The 35 labelled structures support assessment of alignment. Registration pairs should be constructed after partitioning individuals.

## Healthy volunteers and derived representations

The [IXI distribution](https://brain-development.org/ixi-dataset/) offers several MR contrasts under CC BY-SA 3.0. [TorchIO](https://docs.torchio.org/latest/datasets/) describes 566 reduced T1 images with brain masks in IXITiny. This demonstrates a change in sample representation. The documentation does not establish a new population or who produced every mask.

The [HCP Young Adult S1200 release](https://www.humanconnectome.org/study/hcp-young-adult/document/1200-subjects-data-release) distinguishes 1,206 participants from 1,113 with structural scans, 184 with 7T data and 46 with 3T retests. It also documents reprocessing of diffusion MRI. [Group-average maps](https://hcp-db.humanconnectome.org/study/hcp-young-adult/document/extensively-processed-fmri-data-documentation) use different denominators by product. These aggregates cannot be treated as independent scans. The analysis unit changes again when [SIMON](https://doi.org/10.15387/fcp_indi.retro.simon) contributes many sessions of a single volunteer.

## Reuse across research programmes

A [brain MRI foundation model study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061609/) identifies ADNI, OASIS, IXI, HCP S1200 and BraTS 2023 in its data pool. Shared pretraining sources complicate comparisons with downstream benchmarks. The paper establishes collection-level use. Individual training partitions and exact evaluation overlap require identifier-level checks.

## Interpretation and unresolved relationships

The graph is a purposive sample of documented transformations. Its frequencies describe graph targets, with each transformation counted once per target. The [comparative results](evolution/README.md) cannot estimate prevalence across all MRI resources. Open questions include the exact case crosswalk among BraTS and MSD, intersection of OASIS editions, membership of MRI and PET views of ADNI, IXI subset selection and release-specific HCP permissions. Shared names, similar totals and common repository infrastructure were insufficient evidence for merging.
