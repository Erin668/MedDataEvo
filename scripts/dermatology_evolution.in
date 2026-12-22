# How dermatology samples changed

[Verification audit](dermatology_verification_report.md) · [Structured records](../data/exports/dermatology_verified.jsonl) · [Lineage](../data/exports/dermatology_lineage.jsonl)

## What constitutes one example?

In [PH² (2013)](https://pubmed.ncbi.nlm.nih.gov/24110966/), the same dermoscopic image could support a diagnosis, an outline and an assessment of visible structures. The [Groningen MED-NODE archive (2015)](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) instead describes 70 melanoma and 100 naevus photographs taken without dermoscopy. The second collection changes the imaging conditions as well as the prediction problem. Dates alone cannot rank the richness of supervision.

## Shared images, different targets

[ISIC 2016](https://arxiv.org/pdf/1605.01397) evaluated boundaries, features and diagnosis. Its paired feature tracks encoded two patterns as superpixel indicators or masks. In the mask-assisted classification track a lesion outline became an input. Predicting that outline and receiving it as input require different experimental controls.

[ISIC 2017](https://arxiv.org/pdf/1710.05006) included three diagnostic categories alongside feature localization. The [2018 challenge report](https://arxiv.org/pdf/1902.03368) describes two spatial tasks sharing 2,594 training images. Five attribute masks per image yield 12,970 masks. The classification track used a separate benchmark with 10,015 training images. Its [HAM10000 provenance](https://challenge.isic-archive.com/data/) and [lesion groupings](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Training_LesionGroupings.csv) matter for evaluation. Those training images have 7,470 distinct lesion identifiers. A lesion identifier cannot substitute for a patient identifier.

## More context changes what can be evaluated

[Derm7pt](https://pubmed.ncbi.nlm.nih.gov/29993994/) combined clinical photography, dermoscopy and metadata in a 1,011-case study of diagnostic and checklist predictions. [ISIC 2019](https://challenge.isic-archive.com/landing/2019/) compared image-only and metadata-assisted tracks, with an additional test category absent from training. The [subsequent evaluation](https://pubmed.ncbi.nlm.nih.gov/35461690/) examined performance on different source distributions.

The [2020 patient-centric collection](https://www.nature.com/articles/s41597-021-00815-z) links 33,126 training images to 2,056 patients. [PAD-UFES-20](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479321/) separates 1,373 people, 1,641 lesions and 2,298 smartphone photographs. Its [v1 metadata](https://data.mendeley.com/datasets/zr7vgbcyr2/1) include up to 22 clinical features per example. Multiple views make patient-disjoint evaluation a different requirement from splitting image files.

## Parallel tasks and reuse

[DFUC 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC8320006/) defined an ulcer localization problem. The training split contains 2,496 ulcers across 2,000 photographs. [Fitzpatrick17k](https://github.com/mattgroh/fitzpatrick17k) adds skin-type assessments to atlas images, supporting subgroup analysis. A [later data-quality study](https://www.nature.com/articles/s41597-025-04382-5) examined duplication and labels. Neither a bounding box nor an observer-assigned skin type can be interpreted as a verified diagnosis.

The [DermaMNIST transformation](https://arxiv.org/pdf/2010.14925) compresses HAM10000 images to 28 × 28 for a classification benchmark. [CATCH](https://www.cancerimagingarchive.net/collection/catch/) uses polygons on canine pathology slides. [Anti-PD-1 imaging](https://www.cancerimagingarchive.net/collection/anti-pd-1_melanoma/) follows melanoma cases over time. These examples involve different units, species and clinical questions. Their volumes should be reported separately.

## Literature figures are a separate sampling unit

The [ImageCLEFmed 2016 overview](https://ceur-ws.org/Vol-1609/16090219.pdf) describes training material assembled from earlier challenge partitions. For subfigure classification it reports 6,776 training and 4,166 test panels across modalities. The [DVDM category](https://www.imageclef.org/2016/medical) identifies dermatology imagery. It does not turn every panel into a skin photograph or make a panel label a patient diagnosis.

## Cross-edition evaluation

![ISIC identifier reuse](../assets/figures/dermatology_overlap.svg)

The [public manifest comparison](../data/verified/isic_overlap.json) found every 2018 classification training identifier in the 2019 training manifest and every 2018 classification test identifier in the 2019 test manifest. It also found 305 exact matches between the 2016 test and 2017 training partitions. A model trained on a later release may therefore have seen examples used to evaluate an earlier task. The audit compares identifiers only. It cannot detect renamed copies or establish clinical independence.
