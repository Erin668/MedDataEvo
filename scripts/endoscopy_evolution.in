# Endoscopy datasets and the changing unit of prediction

[Audit and field coverage](endoscopy_verification_report.md) · [Lineage](../data/exports/endoscopy_lineage.jsonl)

## What counts as a sample?

The [Kvasir collection](https://datasets.simula.no/kvasir/) presents gastrointestinal findings, landmarks and interventions as image classes. The [2020 HyperKvasir paper](https://www.nature.com/articles/s41597-020-00622-y) distinguishes the 4,000 and 8,000 image Kvasir editions. It also describes 10,662 labeled and 99,417 unlabeled HyperKvasir images alongside 373 videos. The two still-image partitions sum to 110,079. A video remains a separate recording even if a training pipeline samples thousands of frames from it.

[Kvasir-SEG](https://datasets.simula.no/kvasir-seg/) supplies outlines for 1,000 polyp images. This changes the target from assigning an image class to identifying the lesion boundary. [Capsule polyp masks](https://github.com/DebeshJha/Kvasircapsule-SEG) come from a different acquisition route. Common wording in project titles is insufficient to establish shared patients.

## Time, negative evidence and annotation density

The [SUN-SEG description](https://github.com/GewelsJI/VPS/blob/main/docs/DATA_DESCRIPTION.md) divides 158,690 frames into 49,136 positive and 109,554 negative frames. A model can be evaluated for false alarms during intervals without visible polyps as well as delineation when a polyp is present. Within-video similarity makes the recording a useful grouping key for evaluation. [PolypGen](https://www.nature.com/articles/s41597-023-01981-y) adds a center dimension to generalization. A held-out center and a held-out frame answer different questions.

In surgery, [Cholec80](https://github.com/CAMMA-public/camma_dataset_overlaps) is reused across benchmarks. [CholecT50](https://github.com/CAMMA-public/cholect50) describes actions through instrument, verb and target. Its public release announcement dates to February 2023. A challenge date alone cannot establish which videos a researcher could obtain at that time.

[Endoscapes](https://github.com/CAMMA-public/Endoscapes) places a clinical judgment alongside spatial supervision. Three experts assessed critical view of safety on 11,090 frames. Boxes cover 1,933 frames and the public Seg50 subset supplies masks on 493 of those frames. Private Seg201 annotations cover the box set. Evaluating spatial accuracy and agreement with experts therefore requires separate denominators.

## Context beyond a single view

[P2ILF](https://arxiv.org/abs/2401.15753) pairs laparoscopic views with preoperative liver models. Its 167 training images correspond to nine patients. A registration study should keep all views of the same patient together. [FetReg](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25313156/wiki/610166) distinguishes semantic segmentation of placental views from assembling a larger mosaic. The two tasks use different selections and reference information.

[Endo-FM](https://arxiv.org/pdf/2306.16741) uses clips assembled from multiple collections for pretraining. [ColonVQA](https://arxiv.org/pdf/2512.03667) reports 1,100,786 question-answer pairs over 212,742 images. An additional question increases language supervision without adding an independent examination. These examples document different research objectives. They do not establish improved clinical outcomes.

## Reuse and evaluation leakage

The [CAMMA split comparison](https://github.com/CAMMA-public/camma_dataset_overlaps) identifies Cholec80 test videos 67, 68, 70, 71 and 72 in Endoscapes training and 66 in validation. Four Cholec80 training videos also appear in CholecT50 testing. A model trained on one benchmark could encounter the same procedure in another benchmark's test set even when the labels differ.

Before pooling, map local video identifiers to source procedures, preserve center and split assignments, and group derived frames, masks and questions with their parents. Pairwise overlap counts cannot be summed to estimate independent patients. The review retains separate imported records where identifiers or edition mappings are absent.
