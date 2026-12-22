# Verified links

```mermaid
graph LR
  r63b8064da6b410a6["CholecSeg8k"] -->|extracted_from| r7852b0f4972c46f4["Cholec80"]
  rcec623fed2d14156["CholecT50"] -->|overlaps_with| r7852b0f4972c46f4["Cholec80"]
  re1007e75608c624f["BraTS-TCGA-GBM"] -->|reannotated_from| r6a5c5043b2dacf21["TCGA-GBM"]
  r850fdab39ba5d432["BraTS-TCGA-LGG"] -->|reannotated_from| rb2a7d156d7b0a104["TCGA-LGG"]
```

| Source | Relation | Target | Evidence |
|---|---|---|---|
| [CholecSeg8k](../dataset-cards/r-63b8064da6b410a6.md) [↗](https://huggingface.co/datasets/minwoosun/CholecSeg8k) | extracted_from | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Frame-level semantic segmentation](https://arxiv.org/abs/2012.12453) |
| [CholecT50](../dataset-cards/r-cec623fed2d14156.md) [↗](https://cholectriplet2021.grand-challenge.org/) | overlaps_with | [Cholec80](../dataset-cards/r-7852b0f4972c46f4.md) [↗](https://github.com/CAMMA-public/TF-Cholec80) | [Instrument, verb and target triplets](https://github.com/CAMMA-public/cholect50) |
| [BraTS-TCGA-GBM](../dataset-cards/r-e1007e75608c624f.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) | reannotated_from | [TCGA-GBM](../dataset-cards/r-6a5c5043b2dacf21.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-gbm/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-gbm/) |
| [BraTS-TCGA-LGG](../dataset-cards/r-850fdab39ba5d432.md) [↗](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) | reannotated_from | [TCGA-LGG](../dataset-cards/r-b2a7d156d7b0a104.md) [↗](https://www.cancerimagingarchive.net/collection/tcga-lgg/) | [Corrected segmentations and radiomic features](https://www.cancerimagingarchive.net/analysis-result/brats-tcga-lgg/) |
