# Chest radiography datasets and the changing unit of supervision

[Verification register](chest_xray_verification_report.md) · [Cross-institution graph](evolution/chest.md) · [MIMIC lineage](evolution/mimic.md) · [Transformation frequencies](evolution/README.md)

## Clinical observations and study design

The [JSRT reader study (2000)](https://pubmed.ncbi.nlm.nih.gov/10628457/) assembled 154 radiographs with a solitary nodule and 93 without one. That selection allows a controlled analysis of detection. Its positive fraction reflects the study design. The [National Lung Screening Trial](https://www.cancerimagingarchive.net/collection/nlst/) instead assigned 26,732 participants to chest radiography. Trial enrollment, downloadable images and independent reading decisions are different denominators.

The [NIH eight-label paper (2017)](https://arxiv.org/pdf/1705.02315) used 108,948 frontal images and text-mined labels. It also provided manual localization references for a subset. The [fourteen-label distribution](https://www.kaggle.com/nih-chest-xrays/data) lists 112,120 images and 30,805 patients, fewer patients than the earlier paper's 32,717. [CheXNet](https://arxiv.org/abs/1711.05225) documents use of ChestX-ray14 by November 2017. A later [description of the update](https://arxiv.org/pdf/2010.03975) supports continuity of the collection. These sources do not establish a patient-level superset.

## Four source collections

| Resource | Unit and clinical setting | Supervision | Implication for evaluation |
|---|---|---|---|
| [ChestX-ray14](https://www.kaggle.com/nih-chest-xrays/data) | Frontal image, NIH | Report-mined indicators | Compare against reader references where available. |
| [CheXpert](https://arxiv.org/pdf/1901.07031) | Stanford examination with frontal or lateral images, 2002–2017 | Fourteen observations including uncertainty | Report the policy used for uncertain findings and distinguish validation from test adjudication. |
| [MIMIC-CXR 2.0.0](https://physionet.org/content/mimic-cxr/2.0.0/) | BIDMC study with one or more DICOM images and a shared report, 2011–2016 | Free clinical narrative | Split by patient and preserve study membership. |
| [PadChest](https://arxiv.org/pdf/1901.07441) | San Juan, Spain, 2009–2017. Multiple projections and Spanish reports | Physician labels, automated text classification and anatomical concepts | Separate reference provenance from vocabulary size. |

The [MIMIC-CXR paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6908718/) and repository identify 65,379 patients and 227,835 studies. The [JPG paper](https://arxiv.org/pdf/1901.07042) gives 227,827 studies in its abstract and 227,835 reports in the processing description. These denominators remain attached to their sources. A single report applied to several views does not create independent annotations. Similarly, the 27,593 reports used for physician annotation in the PadChest construction diagram should not be divided by all released images to estimate the proportion of manually reviewed examinations.

## Reusing observations to change the target

| Transformation | Documented example | What changes |
|---|---|---|
| Re-encoding | [ChestMNIST](https://arxiv.org/pdf/2010.14925) | The same disease vocabulary is evaluated at 28 × 28 pixels. |
| Local supervision | [ChestX-Det](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) | Boxes and polygon contours on 3,578 NIH images support localization and delineation. |
| Reader measurement | [REFLACX](https://physionet.org/content/reflacx-xray-localization/1.0.0/) | Synchronized readings add fixation traces, speech and ellipses to existing examinations. |
| Clinical and linguistic context | [CheXpert Plus](https://arxiv.org/pdf/2405.19538) | Report sections, demographics and structured text annotations support paired analysis. |
| Grounded reporting | [PadChest-GR](https://arxiv.org/abs/2411.05085) | In 4,555 studies, positive finding sentences can be localized. Negative statements have a different reference structure. |
| Long-tailed recognition | [CXR-LT 2.0.0](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) | The 2024 challenge distinguishes noisy labels, a 406-image expert subset and unseen findings. The deposit dates to 2025. |
| Longitudinal generation | [ICG-CXR](https://arxiv.org/pdf/2503.23149) | 7,784 MIMIC and 3,655 CheXpert Plus quadruples cover 7,388 patients. Repeated observations support change modelling. |

CheXpert Plus illustrates a source-level counting conflict. Sections 3.1 and 3.2 report 223,228 unique images, whereas Table 1 lists 223,462. The study also reports 187,711 distinct reports. A single definitive image count is withheld. The [source paper](https://arxiv.org/pdf/2405.19538) does not justify treating the difference as newly acquired patients.

## Version boundaries and leakage

[CheXmask 0.1](https://physionet.org/content/chexmask-cxr-segmentation-data/0.1/) reports 676,803 masks across six sources under CC BY-NC-SA 4.0. [Version 1.0.0](https://physionet.org/content/chexmask-cxr-segmentation-data/1.0.0/) reports 657,566 across five under CC BY 4.0. CANDID-PTX appears only in the former source list. Aggregate subtraction cannot identify every retained file. The mask licence does not replace a source image agreement.

[NODE21](https://node21.grand-challenge.org/Data/) combines four public collections. Its 1,476 training nodules occur in 1,134 positive images among 4,882 training images. Evaluating a model on a contributing collection after training on a pooled derivative can expose the model to the same observations twice. A reproducible comparison should reconcile source identifiers, check patient and study grouping, document view selection and preserve the provenance of human and machine labels. No image-level hashes or patient identifiers were obtained for this review.


## Additional readers and temporal context

The [NIH reader releases](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) document expert adjudication for four findings on 4,374 images, including 1,962 test images. The separate fourteen-finding review covers 810 posteroanterior images. These counts describe annotation coverage. [CLiP](https://www.nature.com/articles/s41597-021-01066-8) studies catheter and line position in 30,083 radiographs from 3,791 patients. A split by image can therefore distribute observations of one patient across evaluation partitions.

[CheXlocalize](https://aimi.stanford.edu/datasets/chexlocalize) adds spatial delineations and supplies representative points for the test set. [MS-CXR](https://physionet.org/content/ms-cxr/0.1/) associates report phrases with image regions. [MS-CXR-T](https://physionet.org/content/ms-cxr-t/1.0.0/) instead evaluates change across observations. Its 1,326 visual samples from 800 subjects and 361 sentence pairs measure different capabilities and cannot be summed as radiographs.
