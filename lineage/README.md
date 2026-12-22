# Verified links

```mermaid
graph LR
  r63b8064da6b410a6["CholecSeg8k"] -->|extracted_from| r7852b0f4972c46f4["Cholec80"]
  rcec623fed2d14156["CholecT50"] -->|overlaps_with| r7852b0f4972c46f4["Cholec80"]
  re1007e75608c624f["BraTS-TCGA-GBM"] -->|reannotated_from| r6a5c5043b2dacf21["TCGA-GBM"]
  r850fdab39ba5d432["BraTS-TCGA-LGG"] -->|reannotated_from| rb2a7d156d7b0a104["TCGA-LGG"]
  r7e148077144fc00c["ISIC18"] -->|derived_from| re7871498b90e77aa["HAM10000"]
  r5d23b94c459411cd["ISIC19"] -->|merged_from| re7871498b90e77aa["HAM10000"]
  rbd2df1377d736f92["ISIC17"] -->|overlaps_with| rbe073cdac7b1d809["ISIC16"]
  r5d23b94c459411cd["ISIC19"] -->|overlaps_with| rbe073cdac7b1d809["ISIC16"]
  r5d23b94c459411cd["ISIC19"] -->|overlaps_with| rbd2df1377d736f92["ISIC17"]
  r5d23b94c459411cd["ISIC19"] -->|overlaps_with| r7e148077144fc00c["ISIC18"]
  rbf97266205240665["RITE"] -->|reannotated_from| r954f3a162f6b93f7["DRIVE"]
  r8217e7dab772088d["MuReD"] -->|derived_from| rb8239ab07b391f5c["STARE"]
  r8217e7dab772088d["MuReD"] -->|derived_from| re34c0bfb94c4a35c["RFMiD"]
  r73eeeb52b06d0555["CatRelDet"] -->|subset_of| ree17729748444c30["Cataract-101"]
  r32ded821e57921c5["CaDIS"] -->|derived_from| r5a98265b01a2128f["CATARACTS"]
```

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [CholecSeg8k](../dataset-cards/r-63b8064da6b410a6.md) [↗](https://huggingface.co/datasets/minwoosun/CholecSeg8k) | extracted_from | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Frame-level semantic segmentation](https://arxiv.org/abs/2012.12453) — Hong et al. describe 8,080 annotated frames extracted from 17 Cholec80 clips. |
| [CholecT50](../dataset-cards/r-cec623fed2d14156.md) [↗](https://cholectriplet2021.grand-challenge.org/) | overlaps_with | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Instrument, verb and target triplets](https://github.com/CAMMA-public/cholect50) — The authors identify 45 of the 50 videos as Cholec80 videos. |
| [BraTS-TCGA-GBM](../dataset-cards/r-e1007e75608c624f.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) | reannotated_from | [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-gbm/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) — TCIA documents corrected segmentation labels and radiomics for preoperative TCGA-GBM scans. |
| [BraTS-TCGA-LGG](../dataset-cards/r-850fdab39ba5d432.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) | reannotated_from | [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-lgg/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) — TCIA documents corrected segmentation labels and radiomics for preoperative TCGA-LGG scans. |
| [ISIC18](../dataset-cards/r-7e148077144fc00c.md) [↗](https://challenge.isic-archive.com/landing/2018/) | derived_from | [HAM10000](../dataset-cards/r-e7871498b90e77aa.md) [↗](https://doi.org/10.7910/DVN/DBW86T) | [Challenge classification partition](https://challenge.isic-archive.com/data/) — The classification training attribution identifies HAM10000. This does not cover segmentation inputs. |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) [↗](https://challenge.isic-archive.com/landing/2019/) | merged_from | [HAM10000](../dataset-cards/r-e7871498b90e77aa.md) [↗](https://doi.org/10.7910/DVN/DBW86T) | [Expanded sources and diagnostic benchmark](https://challenge.isic-archive.com/data/) — HAM10000 is a cited component of 2019 training. The classification ID comparison measures 10,015 exact matches with 2018 training. |
| [ISIC17](../dataset-cards/r-bd2df1377d736f92.md) [↗](https://challenge.isic-archive.com/landing/2017/) | overlaps_with | [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) [↗](https://challenge.isic-archive.com/landing/2016/) | [Different challenge protocols](https://challenge.isic-archive.com/data/) — Exact identifier intersections measured from public CSVs; see the partition audit. |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) [↗](https://challenge.isic-archive.com/landing/2019/) | overlaps_with | [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) [↗](https://challenge.isic-archive.com/landing/2016/) | [Different challenge protocols](https://challenge.isic-archive.com/data/) — Exact identifier intersections measured from public CSVs; see the partition audit. |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) [↗](https://challenge.isic-archive.com/landing/2019/) | overlaps_with | [ISIC17](../dataset-cards/r-bd2df1377d736f92.md) [↗](https://challenge.isic-archive.com/landing/2017/) | [Different challenge protocols](https://challenge.isic-archive.com/data/) — Exact identifier intersections measured from public CSVs; see the partition audit. |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) [↗](https://challenge.isic-archive.com/landing/2019/) | overlaps_with | [ISIC18](../dataset-cards/r-7e148077144fc00c.md) [↗](https://challenge.isic-archive.com/landing/2018/) | [Shared classification examples](https://challenge.isic-archive.com/data/) — 10,015 training IDs and 1,512 test IDs match exactly across classification editions. |
| [RITE](../dataset-cards/r-bf97266205240665.md) [↗](https://eye.medicine.uiowa.edu/rite-dataset) | reannotated_from | [DRIVE](../dataset-cards/r-954f3a162f6b93f7.md) [↗](https://drive.grand-challenge.org/) | [Same 40 DRIVE sets with vessel type labels.](https://eye.medicine.uiowa.edu/rite-dataset) — Same 40 DRIVE sets with vessel type labels. |
| [MuReD](../dataset-cards/r-8217e7dab772088d.md) [↗](https://data.mendeley.com/datasets/pc4mb3h8hz/1) | derived_from | [STARE](../dataset-cards/r-b8239ab07b391f5c.md) [↗](http://cecas.clemson.edu/~ahoover/stare/) | [MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable.](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) — MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable. |
| [MuReD](../dataset-cards/r-8217e7dab772088d.md) [↗](https://data.mendeley.com/datasets/pc4mb3h8hz/1) | derived_from | [RFMiD](../dataset-cards/r-e34c0bfb94c4a35c.md) [↗](https://riadd.grand-challenge.org/download-all-classes/) | [MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable.](https://api.datacite.org/dois/10.17632/pc4mb3h8hz.1) — MuReD combines ARIA, STARE and RFMiD after processing. Exact intersection unavailable. |
| [CatRelDet](../dataset-cards/r-73eeeb52b06d0555.md) [↗](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) | subset_of | [Cataract-101](../dataset-cards/r-ee17729748444c30.md) [↗](https://zenodo.org/record/1220951) | [22 Cataract-101 videos with action relevance annotations.](https://ftp.itec.aau.at/datasets/ovid/relevant-cat-actions/index.html) — 22 Cataract-101 videos with action relevance annotations. |
| [CaDIS](../dataset-cards/r-32ded821e57921c5.md) [↗](https://cataracts.grand-challenge.org/CaDIS/) | derived_from | [CATARACTS](../dataset-cards/r-5a98265b01a2128f.md) [↗](https://cataracts.grand-challenge.org/) | [CaDIS frames from 25 CATARACTS training videos.](https://arxiv.org/abs/2110.10965) — CaDIS frames from 25 CATARACTS training videos. |
