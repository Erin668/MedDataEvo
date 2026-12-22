# From tissue fields to linked clinical observations

[Verification register](pathology_verification_report.md) · [Field changes](../data/exports/pathology_corrections.csv) · [Lineage](../data/exports/pathology_lineage.jsonl)

## The unit of prediction changes with the question

| Reference | Input and sampling unit | Supervision | Implication for evaluation |
|---|---|---|---|
| [BreakHis, 2016 paper](https://doi.org/10.1109/TBME.2015.2496264) | Breast tissue photographed at four magnifications | Tumor category | Keep observations from a patient together |
| [GlaS, 2017 paper](https://doi.org/10.1016/j.media.2016.08.008) | Colorectal histology fields | Individual gland boundaries | Evaluate separation of adjacent glands |
| [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) | Five lymph node slides per patient | Patient stage and selected lesion contours | Evaluate staging separately from localization |
| [BACH, 2019 paper](https://doi.org/10.1016/j.media.2019.05.010) | Microscopy fields and whole slides | Image classes and region outlines | Track the two denominators independently |
| [MoNuSeg, 2020 paper](https://doi.org/10.1109/TMI.2019.2947628) | Multi-organ H&E fields | Nuclear boundaries | Measure instance quality |
| [BCNB, 2021 paper](https://doi.org/10.3389/fonc.2021.759007) | Primary breast biopsy with clinical information | Axillary nodal status | Hold out whole patients |
| [PANDA, 2022 paper](https://www.nature.com/articles/s41591-021-01620-2) | Digitized prostate biopsies | Gleason grading | Report center-specific performance |

These examples trace different design choices. A publication year does not date acquisition, first release or adoption across the field.

## One specimen can support many observations

The [BreakHis source table](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/) lists four magnifications. The 40× row gives 652 benign and 1,370 malignant images alongside a total of 1,995. The parts sum to 2,022. The page also gives conflicting overall totals. Confirm the archive and patient mapping before pooling the imported magnification views.

[PatchCamelyon](https://github.com/basveeling/pcam) converts CAMELYON16 material into 327,680 small labeled patches. [CAMELYON17](https://camelyon17.grand-challenge.org/Data/) also uses CAMELYON16 lesion-level training material. A shared source is a leakage risk. Establishing the exact intersection requires the slide identifiers and patch coordinates. The patient stage task covers 100 training and 100 test patients, while only 50 slides have detailed annotations within CAMELYON17.

The [PANDA author’s Table 4.1](https://www.wouterbulten.nl/thesis/panda-challenge/) separates Radboud (5,160 biopsies from 1,028 cases) and Karolinska (5,456 biopsies from 1,085 cases). Their sum accounts for the 10,616 development biopsies. The larger study total of 12,625 also includes tuning and validation. Adding the two center records to the development set would double it.

## What a label means depends on scale

The [BACH organizers](https://iciar2018-challenge.grand-challenge.org/Dataset/) describe four equally sized classes of microscopy fields. The [challenge paper](https://www.sciencedirect.com/science/article/pii/S1361841518307941) separates 400 fields from 30 slides. A field diagnosis does not describe where disease occurs across the slide.

[MoNuSeg](https://monuseg.grand-challenge.org/Data/) supplies 30 training fields with approximately 22,000 nuclear boundaries and 14 test fields. [MoNuSAC](https://monusac-2020.grand-challenge.org/) adds cell identity. [CoNIC](https://conic-challenge.grand-challenge.org/) evaluates instance labels and counts by category. Its [organizers](https://grand-challenge.org/blogs/conic-challenge/) document reuse of Lizard with additional annotations. Two models can give similar counts while disagreeing on individual nuclei.

In [WSSS4LUAD](https://wsss4luad.grand-challenge.org/), 10,091 training patches come from 63 slides. Tissue labels can overlap. The [TIGER training sets](https://tiger.grand-challenge.org/Data/) distinguish regional annotations from 195 slides, 93 slides with coarse tumor outlines and 82 slides with visual lymphocyte scores. TIGER reuses BCSS tissue regions and converts NuCLS annotations to cell boxes. Summing those counts would assume disjoint samples without evidence.

## Clinical context and other imaging modalities

[BCNB](https://bcnb.grand-challenge.org/Home/) pairs core-biopsy slides from 1,058 patients with clinical variables and six proposed prediction targets. A cohort size alone does not establish how many patients have each endpoint. [ACROBAT](https://acrobat.grand-challenge.org/) addresses registration of differently stained breast sections. [BCI](https://bci.grand-challenge.org/) supplies 4,873 pairs for stain generation. Two images in one pair represent linked observations.

The [bone marrow cytology study](https://doi.org/10.1182/blood.2020010568) concerns cell morphology. A cell crop, a stained tissue section and a [three-dimensional prostate biopsy](https://www.cancerimagingarchive.net/collection/pca_bx_3dpathology/) have different spatial units. The pathology download table preserves these distinctions and the archive's modality-specific subject counts.

## Language as supervision

[PathVQA](https://arxiv.org/abs/2003.10286) reports 32,799 questions for 4,998 images. The [Quilt repository](https://github.com/wisdomikezogwo/quilt1m) describes automatically curated histopathology image-text pairs. Text can support retrieval or question answering without furnishing a diagnosis or an independent case. Grouping by source image and checking repeated media should precede a split.

These examples establish documented changes in sample structure and supervision. They do not measure clinical effectiveness or provide a deduplicated patient census.
