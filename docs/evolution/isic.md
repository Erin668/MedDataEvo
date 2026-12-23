# ISIC and HAM10000

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/isic.json) · [GRAPHML](../../data/exports/evolution/isic.graphml) · [SVG](../../assets/figures/evolution/isic.svg) · [PDF](../../assets/figures/evolution/isic.pdf) · [HTML](../../assets/figures/evolution/isic.html)

The early ISIC tasks distinguished contour information from diagnosis. In 2016 the mask could be supplied as an input to classification. In 2017 a shared training collection supported boundaries, features and diagnosis [D](https://challenge.isic-archive.com/data/) [S](https://arxiv.org/pdf/1710.05006). The 2018 challenge separated spatial tasks from seven-class diagnosis. The five attribute masks per spatial image explain the difference between 2,594 images and 12,970 masks [A](https://arxiv.org/pdf/1902.03368). The 10,015 classification training images belong to a separate task denominator.

HAM10000 drew on two clinical settings with different acquisition histories. Reference diagnoses also differed in ascertainment [H](https://arxiv.org/pdf/1803.10417). Its use as the training resource for the 2018 diagnosis task establishes benchmark reuse [A](https://arxiv.org/pdf/1902.03368). The 2019 investigators identify both HAM10000 and Barcelona material in training [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) [B](https://arxiv.org/abs/1908.02288). Aggregate attribution also credits MSK [D](https://challenge.isic-archive.com/data/). That credit alone cannot place a particular MSK file in a training split. The added outlier category tested recognition beyond the eight represented training categories [N](https://challenge.isic-archive.com/landing/2019/).

The metadata track changed the information available at inference [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/). In 2020 a patient identifier enabled comparisons among lesions on the same person [Y](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/). This design supports questions about within-patient context. Its position in the challenge sequence does not establish a data transfer from 2019. For these evaluations, image, lesion and patient are distinct units of independence.

DermaMNIST retained seven categories while reducing spatial resolution for an automated learning benchmark [L](https://arxiv.org/pdf/2010.14925). The three partitions contain 10,015 images in aggregate. This transformation changes the computational setting without requiring a new diagnostic reference. The classification manifest audit below measures matching image names, which cannot establish pixel equality or patient identity [D](https://challenge.isic-archive.com/data/).

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2016 | Challenge | [ISIC 2016](../../dataset-cards/r-be073cdac7b1d809.md) | ISIC challenge archive | [D](https://challenge.isic-archive.com/data/) |
| 2017 | Challenge | [ISIC 2017](../../dataset-cards/r-bd2df1377d736f92.md) | ISIC challenge archive | [D](https://challenge.isic-archive.com/data/) [S](https://arxiv.org/pdf/1710.05006) |
| 2018 | Challenge tasks 1–2 | [ISIC 2018 spatial](../../dataset-cards/r-7e148077144fc00c.md) | ISIC challenge archive | [D](https://challenge.isic-archive.com/data/) [A](https://arxiv.org/pdf/1902.03368) |
| 2018 | Dataset paper | [HAM10000](../../dataset-cards/r-e7871498b90e77aa.md) | Vienna dermatology department and Queensland skin cancer practice | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) |
| 2018 | Challenge task 3 | [ISIC 2018 diagnosis](../../dataset-cards/r-7e148077144fc00c.md) | HAM10000 training images | [A](https://arxiv.org/pdf/1902.03368) [D](https://challenge.isic-archive.com/data/) |
| 2019 | Original preprint | BCN20000 | Hospital Clínic, Barcelona, 2010–2016 | [B](https://arxiv.org/abs/1908.02288) |
| 2019 | Challenge task 1 | [ISIC 2019 images](../../dataset-cards/r-5d23b94c459411cd.md) | HAM10000 and Barcelona sources documented for training | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) |
| 2019 | Challenge task 2 | [ISIC 2019 context](../../dataset-cards/r-5d23b94c459411cd.md) | Same challenge image pool as task 1 | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) |
| 2020 | Challenge | [SIIM-ISIC 2020](../../dataset-cards/r-e4864bdc0c75448f.md) | Multicentre series from three continents | [D](https://challenge.isic-archive.com/data/) [Y](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/) |
| 2020 | MedMNIST preprint | DermaMNIST | HAM10000 component only | [L](https://arxiv.org/pdf/2010.14925) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/isic.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E11 | HAM10000 → ISIC 2018 diagnosis | benchmark | The task report attributes its seven-class training set to HAM10000. This attribution excludes the validation and test sets. | [H](https://arxiv.org/pdf/1803.10417) [A](https://arxiv.org/pdf/1902.03368) |
| E12 | HAM10000 → ISIC 2019 images | integration | The challenge study identifies HAM10000 in the pooled training collection. The evaluation also requires outlier recognition. | [D](https://challenge.isic-archive.com/data/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) [N](https://challenge.isic-archive.com/landing/2019/) |
| E13 | BCN20000 → ISIC 2019 images | integration | The Barcelona group describes the planned contribution and the challenge study confirms inclusion. Its entire archive cannot be assigned to training. | [B](https://arxiv.org/abs/1908.02288) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) |
| E14 | ISIC 2019 images → ISIC 2019 context | task view | The second track supplies metadata for the image task. It introduces an input modality while retaining diagnosis as the target. | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) |
| E16 | ISIC 2018 diagnosis ↔ ISIC 2019 images | overlap | The diagnosis editions share training and test image identifiers. Exact matches by split — 2018-train / 2019-train (10,015), 2018-test / 2019-test (1,512). | [D](https://challenge.isic-archive.com/data/) [A](https://arxiv.org/pdf/1902.03368) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) [2018-test](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Test_Supplement.csv) [2018-train](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Training_LesionGroupings.csv) [2019-test](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Test_GroundTruth.csv) [2019-train](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Training_GroundTruth.csv) |
| E29 | ISIC 2016 ↔ ISIC 2017 | overlap | Classification manifests contain shared image identifiers. Exact matches by split — 2016-train / 2017-train (746), 2016-train / 2017-validation (3), 2016-test / 2017-train (305). | [D](https://challenge.isic-archive.com/data/) [2016-test](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Test_GroundTruth.csv) [2016-train](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Training_GroundTruth.csv) [2017-train](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Training_Part3_GroundTruth.csv) [2017-validation](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Validation_Part3_GroundTruth.csv) |
| E30 | ISIC 2016 ↔ ISIC 2019 images | overlap | Classification manifests contain shared image identifiers. Exact matches by split — 2016-train / 2019-train (568), 2016-test / 2019-train (258). | [D](https://challenge.isic-archive.com/data/) [2016-test](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Test_GroundTruth.csv) [2016-train](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Training_GroundTruth.csv) [2019-train](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Training_GroundTruth.csv) |
| E31 | ISIC 2017 ↔ ISIC 2019 images | overlap | Classification manifests contain shared image identifiers. Exact matches by split — 2017-train / 2019-train (717), 2017-validation / 2019-train (2), 2017-test / 2019-train (1). | [D](https://challenge.isic-archive.com/data/) [2017-test](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Test_v2_Part3_GroundTruth.csv) [2017-train](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Training_Part3_GroundTruth.csv) [2017-validation](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Validation_Part3_GroundTruth.csv) [2019-train](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Training_GroundTruth.csv) |
| E32 | HAM10000 → DermaMNIST | benchmark | The original MedMNIST study identifies HAM10000 as the source of DermaMNIST and documents resizing. This attribution does not extend to the rest of MedMNIST. | [L](https://arxiv.org/pdf/2010.14925) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| ISIC 2016 | 900 classification training images. Task 3B also provides masks | Archive benchmark, cross-edition identity unresolved | [D](https://challenge.isic-archive.com/data/) |
| ISIC 2017 | 2,000 training images shared across task views | Archive benchmark, cross-edition identity unresolved | [D](https://challenge.isic-archive.com/data/) [S](https://arxiv.org/pdf/1710.05006) |
| ISIC 2018 spatial | 2,594 training images for spatial tasks | Archive benchmark, cross-edition identity unresolved | [D](https://challenge.isic-archive.com/data/) [A](https://arxiv.org/pdf/1902.03368) |
| HAM10000 | 10,015 dermoscopic images with lesion identity and diagnosis | Two historical clinical collections | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) |
| ISIC 2018 diagnosis | 10,015 training images with separate validation and test partitions | Reused training images, separate evaluation data | [A](https://arxiv.org/pdf/1902.03368) [D](https://challenge.isic-archive.com/data/) |
| BCN20000 | 19,424 dermoscopic images in the original description | Clinical archive, contribution subset unspecified | [B](https://arxiv.org/abs/1908.02288) |
| ISIC 2019 images | 25,331 training images with eight represented categories | Wider training pool than HAM10000, no new acquisition inferred | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) |
| ISIC 2019 context | Image with age, sex and anatomical site metadata | Same images with additional covariates | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) |
| SIIM-ISIC 2020 | 33,126 dermoscopic images grouped by 2,056 patients | Patient-linked cohort, independence from earlier years unknown | [D](https://challenge.isic-archive.com/data/) [Y](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/) |
| DermaMNIST | RGB images resized to 28 × 28 pixels. Original benchmark split 7,007 / 1,003 / 2,005. | Resampled images with inherited labels | [L](https://arxiv.org/pdf/2010.14925) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| ISIC 2016 | Malignancy status | [D](https://challenge.isic-archive.com/data/) |
| ISIC 2017 | Contours, regional features and diagnoses | [D](https://challenge.isic-archive.com/data/) [S](https://arxiv.org/pdf/1710.05006) |
| ISIC 2018 spatial | Lesion boundaries and 12,970 attribute masks across five attributes | [D](https://challenge.isic-archive.com/data/) [A](https://arxiv.org/pdf/1902.03368) |
| HAM10000 | Seven categories supported by pathology, follow-up, consensus or confocal examination | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) |
| ISIC 2018 diagnosis | Seven diagnosis targets and a held-out evaluation | [A](https://arxiv.org/pdf/1902.03368) [D](https://challenge.isic-archive.com/data/) |
| BCN20000 | Clinical lesion categories in challenging presentations | [B](https://arxiv.org/abs/1908.02288) |
| ISIC 2019 images | Diagnosis labels and an additional test-only category | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) |
| ISIC 2019 context | Common lesion identifier in training metadata | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) |
| SIIM-ISIC 2020 | Patient identifiers and metadata with melanoma outcomes | [D](https://challenge.isic-archive.com/data/) [Y](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/) |
| DermaMNIST | Seven diagnostic categories retained | [L](https://arxiv.org/pdf/2010.14925) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| HAM10000 → ISIC 2018 diagnosis | Diversify pigmented lesion training data | Compare diagnostic classifiers | Standardized diagnostic evaluation | Benchmark construction | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) [A](https://arxiv.org/pdf/1902.03368) |
| HAM10000 → ISIC 2019 images | Diversify pigmented lesion training data | Evaluate recognition under class shift | Outlier-aware diagnosis | Dataset expansion, Task reformulation, Dataset combination, Benchmark construction | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) [N](https://challenge.isic-archive.com/landing/2019/) |
| BCN20000 → ISIC 2019 images | Study unconstrained classification | Evaluate recognition under class shift | Outlier-aware diagnosis | Dataset combination, Benchmark construction | [B](https://arxiv.org/abs/1908.02288) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) |
| ISIC 2019 images → ISIC 2019 context | Evaluate recognition under class shift | Evaluate diagnosis with patient covariates | Image and tabular fusion | Multimodal integration, Benchmark construction | [D](https://challenge.isic-archive.com/data/) [N](https://challenge.isic-archive.com/landing/2019/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/) |
| HAM10000 → DermaMNIST | Diversify pigmented lesion training data | Compare automated learning methods on compact images | Low-resolution diagnostic classification | Benchmark construction, Format conversion | [H](https://arxiv.org/pdf/1803.10417) [D](https://challenge.isic-archive.com/data/) [L](https://arxiv.org/pdf/2010.14925) |

## Unresolved relationships

- E15 · ISIC 2017 ↔ ISIC 2018 spatial. Both competitions distributed lesion boundary data through ISIC. The cited descriptions do not establish a matched image list or inherited masks. [D](https://challenge.isic-archive.com/data/) [S](https://arxiv.org/pdf/1710.05006) [A](https://arxiv.org/pdf/1902.03368)
- Which Barcelona and MSK identifiers belong to each split, and how many HAM lesions recur across editions? [B](https://arxiv.org/abs/1908.02288) [D](https://challenge.isic-archive.com/data/) [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/)
- Does any patient in the 2020 cohort occur in the earlier competitions? The published cohort totals cannot answer this. [Y](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/) [D](https://challenge.isic-archive.com/data/)

## Source register

- 2016-test · [ISIC classification manifest 2016-test](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Test_GroundTruth.csv)
- 2016-train · [ISIC classification manifest 2016-train](https://isic-archive.s3.amazonaws.com/challenges/2016/ISBI2016_ISIC_Part3_Training_GroundTruth.csv)
- 2017-test · [ISIC classification manifest 2017-test](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Test_v2_Part3_GroundTruth.csv)
- 2017-train · [ISIC classification manifest 2017-train](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Training_Part3_GroundTruth.csv)
- 2017-validation · [ISIC classification manifest 2017-validation](https://isic-archive.s3.amazonaws.com/challenges/2017/ISIC-2017_Validation_Part3_GroundTruth.csv)
- 2018-test · [ISIC classification manifest 2018-test](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Test_Supplement.csv)
- 2018-train · [ISIC classification manifest 2018-train](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Training_LesionGroupings.csv)
- 2019-test · [ISIC classification manifest 2019-test](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Test_GroundTruth.csv)
- 2019-train · [ISIC classification manifest 2019-train](https://isic-archive.s3.amazonaws.com/challenges/2019/ISIC_2019_Training_GroundTruth.csv)
- A · [Codella et al., ISIC 2018, sections 2.1–2.3 and reference 11](https://arxiv.org/pdf/1902.03368)
- B · [Combalia et al., BCN20000, original abstract](https://arxiv.org/abs/1908.02288)
- D · [ISIC challenge downloads, task counts and attribution](https://challenge.isic-archive.com/data/)
- H · [Tschandl et al., HAM10000, Methods and reference diagnoses](https://arxiv.org/pdf/1803.10417)
- L · [Yang et al., MedMNIST Classification Decathlon, DermaMNIST and Table 1](https://arxiv.org/pdf/2010.14925)
- N · [ISIC 2019, training classes and outlier evaluation](https://challenge.isic-archive.com/landing/2019/)
- P · [ISIC 2019 investigators, training population (indexed Methods excerpt)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295694/)
- S · [Codella et al., ISIC 2017, challenge design](https://arxiv.org/pdf/1710.05006)
- Y · [Rotemberg et al., SIIM-ISIC 2020, Abstract and Background](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843971/)
