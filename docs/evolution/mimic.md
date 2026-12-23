# MIMIC-CXR and its derivatives

[Comparative analysis](README.md) · [JSON](../../data/exports/evolution/mimic.json) · [GRAPHML](../../data/exports/evolution/mimic.graphml) · [SVG](../../assets/figures/evolution/mimic.svg) · [PDF](../../assets/figures/evolution/mimic.pdf) · [HTML](../../assets/figures/evolution/mimic.html)

The clinical unit in MIMIC-CXR was a study. A single report could describe several views. The investigators selected patients through emergency imaging and retrieved their chest studies across the hospital during the observation interval [C](https://physionet.org/content/mimic-cxr/2.0.0/). Treating the report as independent evidence for every image would inflate the number of independent interpretations. The JPG release standardized pixel encoding and converted narrative findings into weak study labels [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/). A classification result on those labels measures agreement with a report-processing pipeline.

Two subsequent strategies addressed spatial information. Chest ImaGenome inferred anatomical relations at scale, including comparisons across examinations [I](https://physionet.org/content/chest-imagenome/1.0.0/). Eye Gaze Data and REFLACX instead recorded new reader behaviour on existing scans [E](https://physionet.org/content/egd-cxr/1.0.0/) [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/). Gaze measures where a reader looked. The explicit abnormality ellipses in REFLACX provide a different target. Neither a reading session nor an ellipse establishes a new patient encounter.

The VQA benchmark selects a frontal image, joins structured annotations and generates questions with paraphrases [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/). Human curation of the underlying test labels does not imply that each question was independently authored. Evaluation should keep questions from a common study together and document whether an upstream model has seen its reports.

## Chronology

Dates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.

| Year | Event | Resource | Clinical or upstream source | Evidence |
|---|---|---|---|---|
| 2019 | Release 2.0.0 | [MIMIC-CXR](../../dataset-cards/r-7c17108a9049e653.md) | BIDMC, Boston. Patients with emergency chest imaging in 2011–2016, followed across the hospital archive in that interval. | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| 2019 | Release 2.0.0 | [MIMIC-CXR-JPG](../../dataset-cards/r-61c7bb9c296df102.md) | MIMIC-CXR DICOM files and reports | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| 2020 | Release 1.0 | [Eye Gaze Data](../../dataset-cards/r-b871a602d150fc0d.md) | MIMIC images selected using emergency notes from MIMIC-IV | [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| 2020 | Use documented by Eye Gaze Data | MIMIC-IV | BIDMC clinical systems. Version used by each derivative unspecified. | [E](https://physionet.org/content/egd-cxr/1.0.0/) [M](https://physionet.org/content/mimiciv/2.2/) |
| 2021 | Release 1.0 | [REFLACX](../../dataset-cards/r-4192e9a062efd2f9.md) | MIMIC frontal radiographs with eligible JPG label records | [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| 2021 | Release 1.0 | [Chest ImaGenome](../../dataset-cards/r-54a291876ddcaac6.md) | MIMIC-CXR images and reports | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| 2024 | Release 1.0 | [MIMIC-CXR-VQA](../../dataset-cards/r-35be90875c607d30.md) | MIMIC-CXR-JPG, Chest ImaGenome and MIMIC-IV | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |

## Documented relationships

![Relationship diagram](../../assets/figures/evolution/mimic.svg)

Arrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.

| ID | Resources | Relation | Evidence and limits | Sources |
|---|---|---|---|---|
| E01 | MIMIC-CXR → MIMIC-CXR-JPG | derivation | Original DICOMs undergo normalization and conversion. Two rule-based systems extract study labels from the reports. | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| E02 | MIMIC-CXR → Chest ImaGenome | derivation | The authors generated 242,072 frontal scene graphs from imaging and 217,013 reports using atlas localization and text rules. | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| E03 | MIMIC-CXR → Eye Gaze Data | derivation | The investigators retrieved matching MIMIC radiographs for the selected cases and recorded fresh interpretations with gaze. | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| E04 | MIMIC-IV → Eye Gaze Data | selection | Emergency notes supplied inclusion and exclusion criteria. No specific database version is inferred. | [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| E05 | MIMIC-CXR → REFLACX | derivation | Five radiologists re-read selected frontal images, recorded dictations and provided localized findings. | [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| E06 | MIMIC-CXR-JPG → REFLACX | selection | Eligibility required presence in the JPG label table. This establishes a filter only. | [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| E07 | MIMIC-CXR-JPG → MIMIC-CXR-VQA | integration | The data description names JPG among the inputs. One frontal view represents a study in the question benchmark. | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| E08 | Chest ImaGenome → MIMIC-CXR-VQA | integration | ImaGenome relations provide answer supervision. Silver labels support development and gold labels support testing. | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| E09 | MIMIC-IV → MIMIC-CXR-VQA | integration | The authors identify linked structured records as a source. The extent of record use per question is unspecified. | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |

## Sample representation

| Resource | Unit and contents | Clinical observations | Sources |
|---|---|---|---|
| MIMIC-CXR | Study with one or more DICOM views and a free-text report. 377,110 images in 227,835 studies. | Retrospective source studies | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| MIMIC-CXR-JPG | Normalized JPEG linked to a study label row | Same radiographs, new encoding and labels | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| Eye Gaze Data | 1,083 cases linking images, audio, gaze and transcripts | Reused imaging with new reader measurements | [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| MIMIC-IV | Patient-linked clinical records including emergency notes | Existing clinical records, separate source | [E](https://physionet.org/content/egd-cxr/1.0.0/) [M](https://physionet.org/content/mimiciv/2.2/) |
| REFLACX | 3,032 reading cases across five readers with synchronized gaze and transcription | Reused imaging with new reader measurements | [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| Chest ImaGenome | Frontal radiograph linked to an anatomy-centred scene graph | Reused imaging with generated and curated supervision | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| MIMIC-CXR-VQA | Representative frontal image with generated questions and answers | Reused imaging and records with generated questions | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |

## Supervision and additional information

| Resource | Targets or contextual information | Sources |
|---|---|---|
| MIMIC-CXR | Clinical narrative at study level | [C](https://physionet.org/content/mimic-cxr/2.0.0/) |
| MIMIC-CXR-JPG | NegBio and CheXpert report labels with uncertainty | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| Eye Gaze Data | Reader attention and dictation aligned to images | [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| MIMIC-IV | Clinical context for cohort selection | [E](https://physionet.org/content/egd-cxr/1.0.0/) [M](https://physionet.org/content/mimiciv/2.2/) |
| REFLACX | Reader labels, anomaly ellipses and fixations | [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| Chest ImaGenome | Atlas boxes, report-derived attributes and temporal comparisons with curated reference data | [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| MIMIC-CXR-VQA | 48 question templates with paraphrases, silver training and validation, gold-source testing | [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |

## Changes in learning objectives

Capabilities are possible evaluation targets. No performance improvement is implied.

| Input → output | Original objective | Subsequent objective | Capability | Transformations | Sources |
|---|---|---|---|---|---|
| MIMIC-CXR → MIMIC-CXR-JPG | Support image and report research | Standardize preprocessing and structured targets | Weakly supervised finding classification | Annotation enrichment, Synthetic annotation generation, Format conversion | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) |
| MIMIC-CXR → Chest ImaGenome | Support image and report research | Structure localized observations and change | Anatomical grounding and longitudinal reasoning | Annotation enrichment, Task reformulation, Synthetic annotation generation | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [I](https://physionet.org/content/chest-imagenome/1.0.0/) |
| MIMIC-CXR → Eye Gaze Data | Support image and report research | Study interpretation across three clinical groups | Multimodal fusion and explanation | Re-annotation, Annotation enrichment, Task reformulation, Multimodal integration | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [E](https://physionet.org/content/egd-cxr/1.0.0/) |
| MIMIC-CXR → REFLACX | Support image and report research | Study implicit localization during dictation | Spatial grounding from reader behaviour | Re-annotation, Annotation enrichment, Task reformulation, Multimodal integration | [C](https://physionet.org/content/mimic-cxr/2.0.0/) [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) |
| MIMIC-CXR-JPG → MIMIC-CXR-VQA | Standardize preprocessing and structured targets | Benchmark medical question answering | Image-conditioned queries and verification | Task reformulation, Dataset combination, Benchmark construction | [J](https://physionet.org/content/mimic-cxr-jpg/2.0.0/) [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| Chest ImaGenome → MIMIC-CXR-VQA | Structure localized observations and change | Benchmark medical question answering | Image-conditioned queries and verification | Task reformulation, Synthetic annotation generation, Dataset combination, Benchmark construction | [I](https://physionet.org/content/chest-imagenome/1.0.0/) [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |
| MIMIC-IV → MIMIC-CXR-VQA | Enable secondary analysis of routine care | Benchmark medical question answering | Image-conditioned queries and verification | Multimodal integration, Dataset combination | [E](https://physionet.org/content/egd-cxr/1.0.0/) [M](https://physionet.org/content/mimiciv/2.2/) [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/) |

## Unresolved relationships

- E10 · Eye Gaze Data ↔ REFLACX. Both reading studies sampled MIMIC images. A shared radiograph remains possible until DICOM identifiers are intersected. [E](https://physionet.org/content/egd-cxr/1.0.0/) [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/)
- Which versions of MIMIC-IV and JPG supplied each record, and which questions actually depend on the linked EHR? [E](https://physionet.org/content/egd-cxr/1.0.0/) [V](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/)
- How many of the 3,032 REFLACX readings correspond to distinct patients across both gaze studies? [R](https://physionet.org/content/reflacx-xray-localization/1.0.0/) [E](https://physionet.org/content/egd-cxr/1.0.0/)

## Source register

- C · [MIMIC-CXR 2.0.0, Abstract and Methods](https://physionet.org/content/mimic-cxr/2.0.0/)
- E · [Eye Gaze Data 1.0, Abstract and cohort selection](https://physionet.org/content/egd-cxr/1.0.0/)
- I · [Chest ImaGenome 1.0, Methods and gold standard](https://physionet.org/content/chest-imagenome/1.0.0/)
- J · [MIMIC-CXR-JPG 2.0.0, Methods and Data description](https://physionet.org/content/mimic-cxr-jpg/2.0.0/)
- M · [MIMIC-IV 2.2, Methods (clinical database context only)](https://physionet.org/content/mimiciv/2.2/)
- R · [REFLACX 1.0, Methods and sampling criteria](https://physionet.org/content/reflacx-xray-localization/1.0.0/)
- V · [MIMIC-Ext-MIMIC-CXR-VQA 1.0, Abstract and Methods](https://physionet.org/content/mimic-ext-mimic-cxr-vqa/1.0.0/)
