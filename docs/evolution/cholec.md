# Cholec80 and surgical video

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/cholec.json) · [GRAPHML](../../data/exports/evolution/cholec.graphml) · [SVG](../../assets/figures/evolution/cholec.svg) · [PDF](../../assets/figures/evolution/cholec.pdf) · [HTML](../../assets/figures/evolution/cholec.html)

Cholec80 paired continuous operative video with temporal phase labels and less frequent tool indicators [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/). A tool-presence label cannot identify a particular instrument pixel. CholecSeg8k addressed that limitation on sampled frames [G](https://arxiv.org/abs/2012.12453). The triplet resources encoded a different relationship, namely the action performed by an instrument on a target [T](https://github.com/CAMMA-public/cholect50). These parallel uses support distinct predictions on material from the same source.

CholecT45 is documented as a subset of CholecT50 [T](https://github.com/CAMMA-public/cholect50). The five additional videos demonstrate expansion relative to the public subset. The source describes an existing surgical pool, so this comparison gives no acquisition date for the extra operations. CholecInstanceSeg subsequently combined dense and sparse selections with instance identifiers [Z](https://github.com/cai4cai/cholec_instance_seg). Its 85 procedures cannot be reconstructed by adding parent video totals because the parents overlap and sampling differs.

Endoscapes pairs assessment of the critical view of safety with detection and segmentation tasks [U](https://github.com/CAMMA-public/Endoscapes). Public Seg50 masks cover 493 of the 1,933 box frames. A private mask view covers all 1,933. The overlap matrix identifies Cholec80 test videos 67, 68, 70, 71 and 72 in Endoscapes training and 66 in validation [X](https://github.com/CAMMA-public/camma_dataset_overlaps). A combined experiment should reconcile procedure IDs before partitioning, even if the prediction targets differ.

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2016 | EndoNet preprint | [Cholec80](../../dataset-cards/r-7852b0f4972c46f4.md) | Hospital of Strasbourg, 13 surgeons | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) |
| 2020 | Preprint | [CholecSeg8k](../../dataset-cards/r-63b8064da6b410a6.md) | 17 Cholec80 clips | [G](https://arxiv.org/abs/2012.12453) |
| 2022 | Public release | CholecT45 | 45 Cholec80 operations | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| 2023 | Public release | [CholecT50](../../dataset-cards/r-cec623fed2d14156.md) | 45 Cholec80 videos plus five from the larger Cholec120 pool | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| 2023 | Edition label | [Endoscapes2023](../../dataset-cards/r-736bae8333ef7e3a.md) | 201 laparoscopic procedures with documented CAMMA overlap | [U](https://github.com/CAMMA-public/Endoscapes) [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| 2023 | Edition subset | [Endoscapes BBox201](../../dataset-cards/r-736bae8333ef7e3a.md) | Endoscapes dissection regions | [U](https://github.com/CAMMA-public/Endoscapes) |
| 2023 | Edition subset | [Endoscapes Seg50](../../dataset-cards/r-967b0c42455a0cc6.md) | Public subset of BBox201 | [U](https://github.com/CAMMA-public/Endoscapes) |
| 2025 | Dataset paper | [CholecInstanceSeg](../../dataset-cards/r-137eb5483194e203.md) | CholecSeg8k, CholecT50 and additional Cholec80 videos | [Z](https://github.com/cai4cai/cholec_instance_seg) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/cholec.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E17 | Cholec80 → CholecSeg8k | derivation | All 8,080 labeled frames were sampled from 17 source clips. Semantic masks change temporal recognition into dense prediction. | [G](https://arxiv.org/abs/2012.12453) |
| E18 | Cholec80 → CholecT45 | derivation | The initial triplet release annotates 45 videos from the workflow collection with structured actions. | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| E19 | CholecT45 → CholecT50 | expansion | The authors explicitly identify the smaller subset. The full edition includes five further videos and spatial box-to-triplet links on five videos. The identity of those two groups need not coincide. | [T](https://github.com/CAMMA-public/cholect50) |
| E20 | Cholec80 → CholecT50 | composition | The parent contributes 45 of 50 videos. This redundant composition fact is excluded as a separate transformation. | [T](https://github.com/CAMMA-public/cholect50) |
| E21 | Cholec80 → CholecInstanceSeg | integration | The sparse partition samples 28 Cholec80 videos outside both the triplet and semantic sources. | [Z](https://github.com/cai4cai/cholec_instance_seg) |
| E22 | CholecSeg8k → CholecInstanceSeg | integration | All 8,080 source frames are retained. Tool instance IDs allow separate objects of one class to be distinguished. | [Z](https://github.com/cai4cai/cholec_instance_seg) |
| E23 | CholecT50 → CholecInstanceSeg | integration | Fifteen sequences contribute all provided frames and 35 are sampled sparsely. The resulting task identifies individual tools. | [Z](https://github.com/cai4cai/cholec_instance_seg) |
| E24 | Cholec80 ↔ Endoscapes2023 | overlap | The authors match five Cholec80 test videos to Endoscapes training and one to validation. The matrix establishes shared operations only. | [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| E25 | CholecT50 ↔ Endoscapes2023 | overlap | Four Endoscapes training and two validation videos match CholecT50 training videos. This is a pairwise count. | [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| E26 | Endoscapes2023 → Endoscapes BBox201 | task view | The box view samples dissection regions every 30 seconds from the same 201 videos. Exact correspondence to every safety rating is unasserted. | [U](https://github.com/CAMMA-public/Endoscapes) |
| E27 | Endoscapes BBox201 → Endoscapes Seg50 | task view | The public mask subset lies strictly inside BBox201. Pixel-level delineation is added on selected frames. | [U](https://github.com/CAMMA-public/Endoscapes) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| Cholec80 | 80 laparoscopic cholecystectomy videos | Source surgical recordings | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) |
| CholecSeg8k | 8,080 frames with semantic labels | Reused frames with new targets | [G](https://arxiv.org/abs/2012.12453) |
| CholecT45 | Video frames with instrument, verb and target | Reused operations with new action labels | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| CholecT50 | 50 videos sampled at 1 Hz | Five additional archived videos relative to T45 | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| Endoscapes2023 | Selected dissection frames from 201 videos | Partially shared operations, remainder unlinked | [U](https://github.com/CAMMA-public/Endoscapes) [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| Endoscapes BBox201 | 1,933 frames from 201 procedures | Same procedures with new spatial annotations | [U](https://github.com/CAMMA-public/Endoscapes) |
| Endoscapes Seg50 | 493 frames from 50 procedures | Subset of annotated frames with new masks | [U](https://github.com/CAMMA-public/Endoscapes) |
| CholecInstanceSeg | Approximately 41,900 annotated frames from 85 procedures | Pooled recordings with new instance supervision | [Z](https://github.com/cai4cai/cholec_instance_seg) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| Cholec80 | Phase at 25 Hz and tool presence at 1 Hz | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) |
| CholecSeg8k | Thirteen pixel classes | [G](https://arxiv.org/abs/2012.12453) |
| CholecT45 | Action triplets at sampled times | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| CholecT50 | 100 triplet categories and spatial links on five videos | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| Endoscapes2023 | Three experts assessed the critical view of safety on 11,090 frames | [U](https://github.com/CAMMA-public/Endoscapes) [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| Endoscapes BBox201 | Six categories of anatomy and tool boxes | [U](https://github.com/CAMMA-public/Endoscapes) |
| Endoscapes Seg50 | Semantic and instance masks | [U](https://github.com/CAMMA-public/Endoscapes) |
| CholecInstanceSeg | Tool masks with instance identifiers | [Z](https://github.com/cai4cai/cholec_instance_seg) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| Cholec80 → CholecSeg8k | Recognize operative phases and tools | Delineate instruments and surgical anatomy | Semantic scene segmentation | Annotation enrichment, Task reformulation | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) [G](https://arxiv.org/abs/2012.12453) |
| Cholec80 → CholecT45 | Recognize operative phases and tools | Recognize fine-grained activity | Compositional action recognition | Annotation enrichment, Task reformulation | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| CholecT45 → CholecT50 | Recognize fine-grained activity | Recognize and localize actions | Instrument–action–target grounding | Dataset expansion, Annotation enrichment | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) |
| Cholec80 → CholecInstanceSeg | Recognize operative phases and tools | Separate individual instruments | Instance segmentation and detection | Annotation enrichment, Task reformulation, Dataset combination | [O](https://arxiv.org/pdf/1602.03012) [F](https://camma.unistra.fr/datasets/) [Z](https://github.com/cai4cai/cholec_instance_seg) |
| CholecSeg8k → CholecInstanceSeg | Delineate instruments and surgical anatomy | Separate individual instruments | Instance segmentation and detection | Annotation enrichment, Task reformulation, Dataset combination | [G](https://arxiv.org/abs/2012.12453) [Z](https://github.com/cai4cai/cholec_instance_seg) |
| CholecT50 → CholecInstanceSeg | Recognize and localize actions | Separate individual instruments | Instance segmentation and detection | Annotation enrichment, Task reformulation, Dataset combination | [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50) [Z](https://github.com/cai4cai/cholec_instance_seg) |
| Endoscapes2023 → Endoscapes BBox201 | Assess safety criteria during dissection | Locate relevant structures | Object detection | Annotation enrichment, Task reformulation | [U](https://github.com/CAMMA-public/Endoscapes) [X](https://github.com/CAMMA-public/camma_dataset_overlaps) |
| Endoscapes BBox201 → Endoscapes Seg50 | Locate relevant structures | Delineate objects within the selected scenes | Semantic and instance segmentation | Annotation enrichment, Task reformulation | [U](https://github.com/CAMMA-public/Endoscapes) |

## Unresolved relationships

- E28 · CholecSeg8k ↔ CholecT45. Both select Cholec80 material. A common operation or frame requires a source mapping between the clips and the 45 videos. [G](https://arxiv.org/abs/2012.12453) [T](https://github.com/CAMMA-public/cholect50)
- Does an overlap at operation level extend to the same time interval and exact frame? Video IDs alone cannot establish this. [X](https://github.com/CAMMA-public/camma_dataset_overlaps)
- The CAMMA catalogue and repository news give different dates for the first triplet subset. Only the year is used. [F](https://camma.unistra.fr/datasets/) [T](https://github.com/CAMMA-public/cholect50)

## Source register

- F · [CAMMA, Cholec80 and triplet data descriptions and release history](https://camma.unistra.fr/datasets/)
- G · [Hong et al., CholecSeg8k, abstract](https://arxiv.org/abs/2012.12453)
- O · [Twinanda et al., EndoNet, Cholec80 acquisition and annotation](https://arxiv.org/pdf/1602.03012)
- T · [CAMMA, CholecT50 composition and spatial annotations](https://github.com/CAMMA-public/cholect50)
- U · [CAMMA, Endoscapes overview and subset definitions](https://github.com/CAMMA-public/Endoscapes)
- X · [CAMMA, split overlap matrix and video IDs](https://github.com/CAMMA-public/camma_dataset_overlaps)
- Z · [CholecInstanceSeg authors, dataset partitions and citation](https://github.com/cai4cai/cholec_instance_seg)
