# Verified links

```mermaid
graph LR
  d389c11dd39785c23["CholecSeg8k"] -->|extracted_from| dc80fbb9cf8f1f258["Cholec80"]
  d0ffc8bc4205ed516["CholecT50"] -->|overlaps_with| dc80fbb9cf8f1f258["Cholec80"]
  da90b4a623eea8052["BraTS-TCGA-GBM"] -->|reannotated_from| da4461dbde16a5a42["TCGA-GBM"]
  d8e4d5f608789f9eb["BraTS-TCGA-LGG"] -->|reannotated_from| d93e184661ed6d2cc["TCGA-LGG"]
```

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [CholecSeg8k](../dataset-cards/r-63b8064da6b410a6.md) [↗](https://huggingface.co/datasets/minwoosun/CholecSeg8k) | extracted_from | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Frame-level semantic segmentation](https://arxiv.org/abs/2012.12453) |
| [CholecT50](../dataset-cards/r-cec623fed2d14156.md) [↗](https://cholectriplet2021.grand-challenge.org/) | overlaps_with | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Instrument, verb and target triplets](https://github.com/CAMMA-public/cholect50) |
| [BraTS-TCGA-GBM](../dataset-cards/r-e1007e75608c624f.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) | reannotated_from | [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-gbm/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) |
| [BraTS-TCGA-LGG](../dataset-cards/r-850fdab39ba5d432.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) | reannotated_from | [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-lgg/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) |
