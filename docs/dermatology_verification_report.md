# Dermatology verification audit

[Inventory](../data/exports/dermatology_verified.jsonl) · [Corrections](../data/exports/dermatology_corrections.csv) · [Lineage](../data/exports/dermatology_lineage.jsonl) · [Evolution](dermatology_evolution.md) · [Statistics](../analysis/dermatology/statistics.json)

The review covered **56 JSON rows, 47 release candidates and 36 dataset IDs**. Source observations were matched to their paired Markdown rows. Repeated references to the same cohort remain separate for provenance.

| Outcome | Count |
|---|---:|
| Records with checked fields | 42 |
| Fully verified releases | 0 |
| Identities requiring resolution | 5 |
| Records with corrections or scope refinements | 32 |
| Correction rows | 63 |
| Multi-track ISIC editions | 4 |
| ISIC task records across five editions | 14 |
| Release merges | 0 |
| Checked release / publication dates | 38 / 30 |
| Candidates with a cited subsequent use | 29 |

## Selection and interpretation

We audited every Dermoscopy entry, screened names, URLs, anatomy, disease and modality for skin, melanoma and wound terms, then checked mixed benchmarks for documented skin components. General anatomy and incidental disease strings require evidence of a relevant cohort or task. Coverage is bounded by the pinned inventory and discoverable documentation. Mixed benchmarks, veterinary slides and mouse imaging are separate strata. Corrections include expanded task descriptions and unit clarifications. No raw field was overwritten.

An em dash means unverified at the release level. The publication date refers to the named paper or first cited report and can be a preprint. Release means a dated edition, deposit or explicitly documented availability. Counts tied to a particular version, component or partition appear on cards. No pooled image or patient total is valid here. A single paper or repository licence never automatically grants access to all source images.

## Candidates

| Card | ID suffix | Scope | Release | Paper | Patients | Images | Review |
|---|---|---|---|---|---|---|---|
| [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) | b1d809 | challenge | 2016 | 2016 | — | — | partial |
| [ISIC17](../dataset-cards/r-bd2df1377d736f92.md) | 736f92 | challenge | 2017 | 2017 | — | — | partial |
| [ISIC18](../dataset-cards/r-7e148077144fc00c.md) | 4fc00c | challenge | 2018 | 2019 | — | — | partial |
| [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) | 9411cd | challenge | 2019 | 2022 | — | — | partial |
| [ISIC20](../dataset-cards/r-e4864bdc0c75448f.md) | 75448f | challenge | 2020 | 2021 | — | — | partial |
| [HAM10000](../dataset-cards/r-e7871498b90e77aa.md) | 0e77aa | skin imaging | 2018 | 2018 | — | 10015 | partial |
| [Derm7pt](../dataset-cards/r-30b635347767076e.md) | 67076e | skin imaging | 2018 | 2018 | — | — | partial |
| [Fitzpatrick17k](../dataset-cards/r-0b045b0aa82c8765.md) | 2c8765 | skin imaging | 2021 | 2021 | — | 16577 | partial |
| [MED-NODE](../dataset-cards/r-70132a8bbaa7b2fc.md) | a7b2fc | skin imaging | 2015 | 2015 | — | 170 | partial |
| [PAD-UFES-20](../dataset-cards/r-687e96b78d9cd121.md) | 9cd121 | skin imaging | 2020 | 2020 | 1373 | 2298 | partial |
| [PH2](../dataset-cards/r-18f7f6bc494e0a35.md) | 4e0a35 | skin imaging | 2013 | 2013 | — | 200 | partial |
| [DFUC 2020](../dataset-cards/r-298e2764196826f8.md) | 6826f8 | skin imaging | 2020 | 2021 | — | 4000 | partial |
| [SD-128 / SD-198 / SD-260](../dataset-cards/r-3f4fddb6f6f1ff18.md) | f1ff18 | skin imaging | — | — | — | — | partial |
| [Monkeypox Skin Image Dataset](../dataset-cards/r-de919b8474dcfc83.md) | dcfc83 | unresolved identity | — | — | — | — | unresolved |
| [Vitiligo Images](../dataset-cards/r-a701a26c23498f94.md) | 498f94 | unresolved identity | — | — | — | — | unresolved |
| [SCDB](../dataset-cards/r-b7d30faf36040170.md) | 040170 | unresolved identity | — | — | — | — | unresolved |
| [Dermofit Image Library](../dataset-cards/r-cdfdf508bc5f1b34.md) | 5f1b34 | skin imaging | — | 2013 | — | 1300 | partial |
| [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) | b510e5 | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-5c13abbf631884c7.md) | 1884c7 | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016 (Duplicate)](../dataset-cards/r-ee13fa1cbc9fd28d.md) | 9fd28d | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-8199174b7886c34a.md) | 86c34a | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-1c11c51bb44eb5d8.md) | 4eb5d8 | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-1bf989677a87e175.md) | 87e175 | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-ce3e446857e69adf.md) | e69adf | mixed benchmark | 2016 | 2016 | — | — | partial |
| [ImageCLEF 2015](../dataset-cards/r-042358a366fe1ce8.md) | fe1ce8 | mixed benchmark | 2015 | 2015 | — | — | partial |
| [ImageCLEF 2015](../dataset-cards/r-4afcef733acec7ca.md) | cec7ca | mixed benchmark | 2015 | 2015 | — | — | partial |
| [ImageCLEF 2016](../dataset-cards/r-56e284a2d3cb76bb.md) | cb76bb | unresolved identity | — | — | — | — | unresolved |
| [GSB2016](../dataset-cards/r-45ea7f23819e6870.md) | 9e6870 | unresolved identity | — | — | — | — | unresolved |
| [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) | 4244e1 | mixed benchmark | 2020 | 2021 | — | — | partial |
| [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) | fececd | mixed benchmark | 2020 | 2021 | — | — | partial |
| [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) | d1e268 | mixed benchmark | 2020 | 2021 | — | — | partial |
| [PanNuke](../dataset-cards/r-81e9ada5473e7017.md) | 3e7017 | mixed pathology | — | 2020 | — | — | partial |
| [PanNuke (Seg)](../dataset-cards/r-a1a760d5bf342aa0.md) | 342aa0 | mixed pathology | — | 2020 | — | 7901 | partial |
| [MIDOG2022](../dataset-cards/r-c2be547a7a5f499e.md) | 5f499e | comparative pathology | 2022 | — | — | — | partial |
| [Pan-Cancer-Nuclei-Seg](../dataset-cards/r-6d883cd58fdd86c4.md) | dd86c4 | mixed pathology | 2020 | 2019 | — | — | partial |
| [TIL-WSI-TCGA](../dataset-cards/r-382cf8367373ec80.md) | 73ec80 | mixed pathology | 2018 | 2018 | — | — | partial |
| [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) | 4cf9e4 | melanoma oncology | 2022 | — | — | — | partial |
| [CMB-MEL](../dataset-cards/r-c12cfe1615bd875c.md) | bd875c | melanoma oncology | 2022 | — | — | — | partial |
| [CMB-MEL](../dataset-cards/r-67bae33f394536a3.md) | 4536a3 | melanoma oncology | 2022 | — | — | — | partial |
| [CMB-MEL](../dataset-cards/r-3864d07a1bcfb66d.md) | cfb66d | melanoma oncology | 2022 | — | — | — | partial |
| [CMB-MEL](../dataset-cards/r-2dcffee0e51e10a0.md) | 1e10a0 | melanoma oncology | 2022 | — | — | — | partial |
| [CMB-MEL](../dataset-cards/r-8c9ebddcff5f9693.md) | 5f9693 | melanoma oncology | 2022 | — | — | — | partial |
| [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) | edd60c | melanoma oncology | 2018 | — | — | — | partial |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-cc0433994b86efce.md) | 86efce | melanoma oncology | 2018 | — | 47 | 234113 | partial |
| [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-edf3c44f416c270c.md) | 6c270c | melanoma oncology | 2018 | — | 47 | 234113 | partial |
| [CATCH](../dataset-cards/r-4a346a7aefd67746.md) | d67746 | comparative pathology | 2022 | 2022 | — | 350 | partial |
| [PDMR-425362-245-T](../dataset-cards/r-2bafd39c2f0c44e9.md) | 0c44e9 | preclinical melanoma | 2020 | — | — | — | partial |

## Unresolved identity

| Inventory name | Release ID | Reason |
|---|---|---|
| Monkeypox Skin Image Dataset | r-de919b8474dcfc83 | Heywhale returned a workspace shell. No authoritative match to the 40.2k entry. Do not substitute similarly named mpox collections. |
| Vitiligo Images | r-a701a26c23498f94 | Heywhale returned no readable dataset documentation. The title and count alone cannot identify the collection. |
| SCDB | r-b7d30faf36040170 | OpenDataLab unavailable. A synthetic concept-localization project shares this acronym. No verified crosswalk. |
| ImageCLEF 2016 | r-56e284a2d3cb76bb | Missing link and ambiguous medical subtask. Do not transfer the official edition counts. |
| GSB2016 | r-45ea7f23819e6870 | GSB2016 points to ImageCLEF but the alias is not established. |

## ISIC tasks

Counts describe training targets, not individual pixel decisions. Repeated pool names identify shared task inputs. Different pool names do not guarantee disjointness.

| Pool / track | Task | Input | Output | Train | Val | Test | Training annotations | Terms |
|---|---|---|---|---|---|---|---|---|
| [16-main / 1](https://challenge.isic-archive.com/data/) | [Lesion segmentation](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Binary lesion mask | 900 | — | 379 | 900 masks | CC0 |
| [16-features / 2](https://challenge.isic-archive.com/data/) | [Dermoscopic feature localization](https://arxiv.org/pdf/1605.01397) | Dermoscopic image + Superpixels | Globule and streak indicators | 807 | — | 335 | 807 feature files | CC0 |
| [16-features / 2B](https://challenge.isic-archive.com/data/) | [Dermoscopic feature segmentation](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Globule and streak masks | 807 | — | 335 | 1614 masks | CC0 |
| [16-main / 3](https://challenge.isic-archive.com/data/) | [Disease classification](https://arxiv.org/pdf/1605.01397) | Dermoscopic image | Malignancy label | 900 | — | 379 | 900 labels | CC0 |
| [16-main / 3B](https://challenge.isic-archive.com/data/) | [Mask-assisted disease classification](https://arxiv.org/pdf/1605.01397) | Dermoscopic image + Lesion mask | Malignancy label | 900 | — | 379 | 900 labels | CC0 |
| [17-main / 1](https://challenge.isic-archive.com/data/) | [Lesion segmentation](https://arxiv.org/pdf/1710.05006) | Dermoscopic image | Binary lesion mask | 2000 | 150 | 600 | 2000 masks | CC0 |
| [17-main / 2](https://challenge.isic-archive.com/data/) | [Dermoscopic feature localization](https://arxiv.org/pdf/1710.05006) | Dermoscopic image + Superpixels | Four feature indicators | 2000 | 150 | 600 | 2000 feature files | CC0 |
| [17-main / 3](https://challenge.isic-archive.com/data/) | [Disease classification](https://arxiv.org/pdf/1710.05006) | Dermoscopic image | Lesion diagnosis | 2000 | 150 | 600 | 2000 diagnostic rows | CC0 |
| [18-spatial / 1](https://challenge.isic-archive.com/data/) | [Lesion segmentation](https://arxiv.org/pdf/1902.03368) | Dermoscopic image | Binary lesion mask | 2594 | 100 | 1000 | 2594 masks | CC0 |
| [18-spatial / 2](https://challenge.isic-archive.com/data/) | [Lesion attribute detection](https://arxiv.org/pdf/1902.03368) | Dermoscopic image | Five attribute masks | 2594 | 100 | 1000 | 12970 masks | CC0 |
| [18-diagnosis / 3](https://challenge.isic-archive.com/data/) | [Disease classification](https://arxiv.org/pdf/1902.03368) | Dermoscopic image | Seven-class diagnosis | 10015 | 193 | 1512 | 10015 diagnostic rows | CC BY-NC (training) |
| [19-main / 1](https://challenge.isic-archive.com/data/) | [Image-only classification](https://challenge.isic-archive.com/landing/2019/) | Dermoscopic image | Diagnostic category with out-of-training option | 25331 | — | 8238 | 25331 diagnostic rows | CC BY-NC |
| [19-main / 2](https://challenge.isic-archive.com/data/) | [Metadata-assisted classification](https://challenge.isic-archive.com/landing/2019/) | Dermoscopic image + Age, sex and site | Diagnostic category with out-of-training option | 25331 | — | 8238 | 25331 diagnostic rows | CC BY-NC |
| [20-main / 1](https://challenge.isic-archive.com/data/) | [Melanoma classification](https://pubmed.ncbi.nlm.nih.gov/33510154/) | Dermoscopic image + Patient context | Malignant status | 33126 | — | 10982 | 33126 training targets | CC BY-NC 4.0 |

## Classification overlap

![Shared identifiers](../assets/figures/dermatology_overlap.svg)

[Manifest URLs, hashes and all pairwise comparisons](../data/verified/isic_overlap.json). The comparison uses image identifiers only. No exact match with 2020 was found in these tables. This does not rule out alternate names, visually similar images or shared patients. A [published analysis](https://pubmed.ncbi.nlm.nih.gov/34852988/) also reports cross-partition duplication. The second column of counts removes a terminal `_downsampled` from filenames. These additional matches require separate interpretation. Neither procedure proves pixel equality, patient identity or absence of other reuse. Unlisted pairs had zero matches under both rules. The 2018 validation set and spatial tracks were outside this CSV comparison. The 2020 archive flags 425 duplicate entries independently.

| Partition A | Partition B | Exact IDs | After suffix removal |
|---|---|---|---|
| 2016-train | 2017-train | 746 | 746 |
| 2016-train | 2017-validation | 3 | 3 |
| 2016-train | 2019-train | 568 | 859 |
| 2016-test | 2017-train | 305 | 305 |
| 2016-test | 2019-train | 258 | 353 |
| 2017-train | 2019-train | 717 | 2000 |
| 2017-validation | 2019-train | 2 | 150 |
| 2017-test | 2019-train | 1 | 595 |
| 2018-train | 2019-train | 10015 | 10015 |
| 2018-test | 2019-test | 1512 | 1512 |

## Evidence and limits by record

- [ISIC16](../dataset-cards/r-be073cdac7b1d809.md) (b1d809) — ISIC 2016 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. [1](https://challenge.isic-archive.com/data/) [2](https://arxiv.org/abs/1605.01397) [3](https://challenge.isic-archive.com/landing/2016/) [4](https://arxiv.org/pdf/1605.01397) [5](https://arxiv.org/pdf/2512.21472) [6](https://pubmed.ncbi.nlm.nih.gov/34852988/)
- [ISIC17](../dataset-cards/r-bd2df1377d736f92.md) (736f92) — ISIC 2017 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. [1](https://challenge.isic-archive.com/data/) [2](https://arxiv.org/abs/1710.05006) [3](https://challenge.isic-archive.com/landing/2017/) [4](https://arxiv.org/pdf/1710.05006) [5](https://arxiv.org/pdf/2512.21472) [6](https://pubmed.ncbi.nlm.nih.gov/34852988/)
- [ISIC18](../dataset-cards/r-7e148077144fc00c.md) (4fc00c) — ISIC 2018 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. [1](https://challenge.isic-archive.com/data/) [2](https://arxiv.org/abs/1902.03368) [3](https://challenge.isic-archive.com/landing/2018/) [4](https://arxiv.org/pdf/1902.03368) [5](https://arxiv.org/pdf/2512.21472) [6](https://isic-archive.s3.amazonaws.com/challenges/2018/ISIC2018_Task3_Training_LesionGroupings.csv) [7](https://www.nature.com/articles/s41598-024-81961-3) [8](https://pubmed.ncbi.nlm.nih.gov/34852988/)
- [ISIC19](../dataset-cards/r-5d23b94c459411cd.md) (9411cd) — ISIC 2019 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. [1](https://challenge.isic-archive.com/data/) [2](https://pubmed.ncbi.nlm.nih.gov/35461690/) [3](https://challenge.isic-archive.com/landing/2019/) [4](https://pubmed.ncbi.nlm.nih.gov/34852988/)
- [ISIC20](../dataset-cards/r-e4864bdc0c75448f.md) (75448f) — ISIC 2020 challenge. Counts are partition-specific. No verified unique patient count across all splits. Year of publication denotes the named public report, which may be a preprint. The release year is the challenge edition. [1](https://challenge.isic-archive.com/data/) [2](https://pubmed.ncbi.nlm.nih.gov/33510154/) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10334907/) [4](https://pubmed.ncbi.nlm.nih.gov/34852988/)
- [HAM10000](../dataset-cards/r-e7871498b90e77aa.md) (0e77aa) — HAM10000 training collection. Multiple views can refer to one lesion. Patient count and image-level correspondence across editions remain unknown. [1](https://arxiv.org/pdf/1803.10417) [2](https://pubmed.ncbi.nlm.nih.gov/30106392/) [3](https://challenge.isic-archive.com/data/) [4](https://arxiv.org/pdf/2512.21472) [5](https://api.datacite.org/dois/10.7910/DVN/DBW86T)
- [Derm7pt](../dataset-cards/r-30b635347767076e.md) (67076e) — Derm7pt: clinical and dermoscopic views with structured clinical context. First documented download in the reviewed author sources is in 2018. Lesion cases are neither image nor patient counts. [1](https://derm.cs.sfu.ca/Welcome.html) [2](https://pubmed.ncbi.nlm.nih.gov/29993994/) [3](https://derm.cs.sfu.ca/Download.html) [4](https://www.nature.com/articles/s41598-026-84440-z) [5](https://github.com/jeremykawahara/derm7pt/blob/77953d8a0701608d6177f1d19e6790d65a1ed1b1/README.md)
- [Fitzpatrick17k](../dataset-cards/r-0b045b0aa82c8765.md) (2c8765) — Fitzpatrick17k atlas photos and skin-type annotations. Individual image rights and unique people cannot be established from the repository licence. [1](https://github.com/mattgroh/fitzpatrick17k) [2](https://openaccess.thecvf.com/content/CVPR2021W/ISIC/papers/Groh_Evaluating_Deep_Neural_Networks_Trained_on_Clinical_Images_in_Dermatology_CVPRW_2021_paper.pdf) [3](https://www.nature.com/articles/s41597-025-04382-5) [4](https://github.com/mattgroh/fitzpatrick17k/commit/bb8c35f893156c4fb24dee14f48d404675738dfd)
- [MED-NODE](../dataset-cards/r-70132a8bbaa7b2fc.md) (a7b2fc) — MED-NODE digital clinical photographs. Formal licence, patient identities and first release year were not established. [1](https://www.cs.rug.nl/~imaging/databases/melanoma_naevi/) [2](https://doi.org/10.1016/j.eswa.2015.04.034) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8921379/)
- [PAD-UFES-20](../dataset-cards/r-687e96b78d9cd121.md) (9cd121) — PAD-UFES-20 v1. Patients may contribute several lesions and images. No complete count of non-missing clinical feature values. [1](https://data.mendeley.com/datasets/zr7vgbcyr2/1) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479321/) [3](https://www.nature.com/articles/s41598-026-84440-z)
- [PH2](../dataset-cards/r-18f7f6bc494e0a35.md) (4e0a35) — PH² manual dermatological assessment. Live homepage returned 404. The indexed university documentation and original abstract were inspected. Current delivery mechanism unknown. [1](https://pubmed.ncbi.nlm.nih.gov/24110966/) [2](https://arxiv.org/pdf/1803.10417) [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8921379/) [4](https://www.fc.up.pt/addi/ph2%20database.html)
- [DFUC 2020](../dataset-cards/r-298e2764196826f8.md) (6826f8) — DFUC 2020 wound photography. Main train and test sets only. The additional 200 sanity-check images are outside the 4,000 main images. Patient count and reuse licence unknown. [1](https://dfu-challenge.github.io/dfuc2020.html) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8320006/) [3](https://arxiv.org/abs/2004.11853) [4](https://arxiv.org/abs/2010.03341)
- [SD-128 / SD-198 / SD-260](../dataset-cards/r-3f4fddb6f6f1ff18.md) (f1ff18) — Three named clinical disease benchmarks in one imported row. Separate counts below. The catalogue URL points to an unrelated workshop. No combined image total or inferred release date. The imported workshop URL cannot establish the release date. [1](https://xiaoxiaosun.com/docs/2016-eccv-sd198.pdf) [2](https://orca.cardiff.ac.uk/id/eprint/123154/1/self-paced-skin-TNNLS-postprint.pdf) [3](https://mmcheng.net/spbl/) [4](https://github.com/xpwu95/SPBL_Pytorch)
- [Monkeypox Skin Image Dataset](../dataset-cards/r-de919b8474dcfc83.md) (dcfc83) — Candidate only Heywhale returned a workspace shell. No authoritative match to the 40.2k entry. Do not substitute similarly named mpox collections. 
- [Vitiligo Images](../dataset-cards/r-a701a26c23498f94.md) (498f94) — Candidate only Heywhale returned no readable dataset documentation. The title and count alone cannot identify the collection. 
- [SCDB](../dataset-cards/r-b7d30faf36040170.md) (040170) — Candidate only OpenDataLab unavailable. A synthetic concept-localization project shares this acronym. No verified crosswalk. 
- [Dermofit Image Library](../dataset-cards/r-cdfdf508bc5f1b34.md) (5f1b34) — Dermofit Image Library. Standardized skin lesion photography. No verified patient count or precise first release date. The inventory workshop URL is not the owner catalogue. The imported workshop URL cannot establish the release date. [1](https://licensing.edinburgh-innovations.ed.ac.uk/product/dermofit-image-library) [2](https://homepages.inf.ed.ac.uk/rbf/DERMOFIT/datasets.htm) [3](https://arxiv.org/pdf/2512.21472)
- [ImageCLEF 2016](../dataset-cards/r-7f07cbbfb3b510e5.md) (b510e5) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016](../dataset-cards/r-5c13abbf631884c7.md) (1884c7) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016 (Duplicate)](../dataset-cards/r-ee13fa1cbc9fd28d.md) (9fd28d) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016](../dataset-cards/r-8199174b7886c34a.md) (86c34a) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016](../dataset-cards/r-1c11c51bb44eb5d8.md) (4eb5d8) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016](../dataset-cards/r-1bf989677a87e175.md) (87e175) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2016](../dataset-cards/r-ce3e446857e69adf.md) (e69adf) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2016/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf) [3](https://ceur-ws.org/Vol-1609/16090304.pdf)
- [ImageCLEF 2015](../dataset-cards/r-042358a366fe1ce8.md) (fe1ce8) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2015/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf)
- [ImageCLEF 2015](../dataset-cards/r-4afcef733acec7ca.md) (cec7ca) — Medical track only. DVDM is a dermatology modality class, not a diagnosis. No skin-only count, rights or unambiguous mapping of the imported sample string to a subtask. Repeated mentions are not pooled. [1](https://www.imageclef.org/2015/medical) [2](https://ceur-ws.org/Vol-1609/16090219.pdf)
- [ImageCLEF 2016](../dataset-cards/r-56e284a2d3cb76bb.md) (cb76bb) — Possible medical challenge reference only Missing link and ambiguous medical subtask. Do not transfer the official edition counts. 
- [GSB2016](../dataset-cards/r-45ea7f23819e6870.md) (9e6870) — Possible medical challenge reference only GSB2016 points to ImageCLEF but the alias is not established. 
- [MedMNIST](../dataset-cards/r-5b581482ff4244e1.md) (4244e1) — DermaMNIST component of MedMNIST v1 only. Other components are outside the scope. The imported MedMNIST records describe the same benchmark in several categories. Never sum these rows. [1](https://medmnist.com/v1) [2](https://arxiv.org/pdf/2010.14925) [3](https://www.nature.com/articles/s41597-025-04382-5) [4](https://zenodo.org/records/4269852)
- [MedMNIST](../dataset-cards/r-840eaf05fefececd.md) (fececd) — DermaMNIST component of MedMNIST v1 only. Other components are outside the scope. The imported MedMNIST records describe the same benchmark in several categories. Never sum these rows. [1](https://medmnist.com/v1) [2](https://arxiv.org/pdf/2010.14925) [3](https://www.nature.com/articles/s41597-025-04382-5) [4](https://zenodo.org/records/4269852)
- [MedMNIST](../dataset-cards/r-2dcad31f54d1e268.md) (d1e268) — DermaMNIST component of MedMNIST v1 only. Other components are outside the scope. The imported MedMNIST records describe the same benchmark in several categories. Never sum these rows. [1](https://medmnist.com/v1) [2](https://arxiv.org/pdf/2010.14925) [3](https://www.nature.com/articles/s41597-025-04382-5) [4](https://zenodo.org/records/4269852)
- [PanNuke](../dataset-cards/r-81e9ada5473e7017.md) (3e7017) — PanNuke. Skin is one tissue class in a multi-tissue histology benchmark. The skin row denotes a nuclei count, not people or images. Original and repackaged distributions are not additive. [1](https://warwick.ac.uk/fac/sci/dcs/research/tia/data/pannuke) [2](https://arxiv.org/pdf/2003.10778) [3](https://huggingface.co/datasets/RationAI/PanNuke)
- [PanNuke (Seg)](../dataset-cards/r-a1a760d5bf342aa0.md) (342aa0) — PanNuke. Skin is one tissue class in a multi-tissue histology benchmark. The skin row denotes a nuclei count, not people or images. Original and repackaged distributions are not additive. [1](https://warwick.ac.uk/fac/sci/dcs/research/tia/data/pannuke) [2](https://arxiv.org/pdf/2003.10778) [3](https://huggingface.co/datasets/RationAI/PanNuke)
- [MIDOG2022](../dataset-cards/r-c2be547a7a5f499e.md) (5f499e) — MIDOG 2022. Canine mast cell tumour subset. Mixed species and histologies. Fifty training cases are not a human denominator. [1](https://midog.deepmicroscopy.org/2022/the-dataset) [2](https://zenodo.org/records/6547151)
- [Pan-Cancer-Nuclei-Seg](../dataset-cards/r-6d883cd58fdd86c4.md) (dd86c4) — Skin cutaneous melanoma (SKCM) appears among multiple TCGA tumour types. Whole-collection counts include other tumours. No SKCM patient denominator was established. [1](https://www.cancerimagingarchive.net/analysis-result/pan-cancer-nuclei-seg/)
- [TIL-WSI-TCGA](../dataset-cards/r-382cf8367373ec80.md) (73ec80) — Skin cutaneous melanoma (SKCM) appears among multiple TCGA tumour types. Whole-collection counts include other tumours. No SKCM patient denominator was established. [1](https://www.cancerimagingarchive.net/analysis-result/til-wsi-tcga/)
- [CMB-MEL](../dataset-cards/r-167cb56dc94cf9e4.md) (4cf9e4) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CMB-MEL](../dataset-cards/r-c12cfe1615bd875c.md) (bd875c) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CMB-MEL](../dataset-cards/r-67bae33f394536a3.md) (4536a3) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CMB-MEL](../dataset-cards/r-3864d07a1bcfb66d.md) (cfb66d) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CMB-MEL](../dataset-cards/r-2dcffee0e51e10a0.md) (1e10a0) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CMB-MEL](../dataset-cards/r-8c9ebddcff5f9693.md) (5f9693) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cmb-mel/)
- [CPTAC-CM](../dataset-cards/r-3b20e0f4d0edd60c.md) (edd60c) — Current TCIA collection, version 12. This is a collection-level crosswalk. The imported row has no version identifier. Version 12 counts cannot be backfilled as historical counts. Do not add modality-specific subjects. Release year refers to the first collection version. [1](https://www.cancerimagingarchive.net/collection/cptac-cm/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9701687/)
- [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-cc0433994b86efce.md) (86efce) — Anti-PD-1 melanoma imaging, version 1. Repeated inventory views of one collection. Image counts denote DICOM instances. No formal benchmark task or complete response annotation inventory established. [1](https://www.cancerimagingarchive.net/collection/anti-pd-1_melanoma/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11901343/)
- [Anti-PD-1 Immunotherapy Melanoma](../dataset-cards/r-edf3c44f416c270c.md) (6c270c) — Anti-PD-1 melanoma imaging, version 1. Repeated inventory views of one collection. Image counts denote DICOM instances. No formal benchmark task or complete response annotation inventory established. [1](https://www.cancerimagingarchive.net/collection/anti-pd-1_melanoma/) [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11901343/)
- [CATCH](../dataset-cards/r-4a346a7aefd67746.md) (d67746) — CATCH canine skin tumours. Animal subjects are excluded from human patient counts. [1](https://www.cancerimagingarchive.net/collection/catch/) [2](https://pubmed.ncbi.nlm.nih.gov/36167846/)
- [PDMR-425362-245-T](../dataset-cards/r-2bafd39c2f0c44e9.md) (0c44e9) — Metastatic melanoma xenograft imaging. Twenty mouse subjects are not twenty patients. The archive distinguishes raw MR storage objects. [1](https://www.cancerimagingarchive.net/collection/pdmr-425362-245-t/)

## Screened exclusions

- [The Visible Human Project](https://www.nlm.nih.gov/research/visible/visible_human.html) · r-2c9f7a9b14af0301 — Whole-body anatomical reference, no dedicated skin-lesion benchmark established
- [The Visible Human Project](https://www.nlm.nih.gov/research/visible/visible_human.html) · r-cdc7ee8d1cc0340a — Same general anatomical reference
- [CMB-GEC](https://www.cancerimagingarchive.net/collection/cmb-gec/) · r-af79519cc860fb3b — Gastroesophageal cancer
- [CMB-GEC](https://www.cancerimagingarchive.net/collection/cmb-gec/) · r-db9ce831e9a2e83a — Gastroesophageal cancer
- [CMB-GEC](https://www.cancerimagingarchive.net/collection/cmb-gec/) · r-3117e097c4b58380 — Gastroesophageal cancer
- [SN-AM](https://www.cancerimagingarchive.net/collection/sn-am/) · r-b8cb4ba17b9bfab1 — Bone marrow stain normalization for leukaemia and myeloma
- [SARAS-ESAD](https://arxiv.org/abs/2104.03178) · r-1abf31a516a59413 — Endoscopic surgical actions
- [2018 Data Science Bowl](https://www.nature.com/articles/s41592-019-0612-7) · r-a9fa68825b01fe8a — General nucleus segmentation without identified skin subset
- [BigNeuron](https://www.nature.com/articles/s41592-023-01848-5) · r-9b08e9bc63652bb6 — Neuron reconstruction
- [SurgVisDom](https://arxiv.org/abs/2102.13644) · r-84c28cc47fc6a791 — Surgical visual domain adaptation
- [MELA22](https://mela.grand-challenge.org/Task/) · r-25027fcf0e8a32a3 — Mediastinal lesions, unrelated to melanoma
- [ImageCLEFtuberculosis 2018](https://www.imageclef.org/2018/tuberculosis) · r-a5cdc9c4fbff2dfb — Tuberculosis challenge
- [ImageCLEF 2017 Tuberculosis](https://www.imageclef.org/2017/tuberculosis) · r-fec7082b862c58ea — Tuberculosis challenge

## Reproduction

Run `python scripts/pipeline.py` offline and `python -m unittest discover -s tests -v`. The optional network command `python scripts/check_isic_overlap.py` reads only public tables and regenerates aggregate ID intersections. Review changed checksums before accepting a new snapshot. No image, individual metadata row or patient identifier is distributed.

## Component-level lineage

| Source | Relation | Target | Scope |
|---|---|---|---|
| [ISIC18](https://challenge.isic-archive.com/data/) | derived_from | HAM10000 | Task 3 training only |
| [ISIC19](https://challenge.isic-archive.com/data/) | merged_from | HAM10000 | Training component |
| [ISIC17](https://challenge.isic-archive.com/data/) | overlaps_with | ISIC16 | Classification manifests |
| [ISIC19](https://challenge.isic-archive.com/data/) | overlaps_with | ISIC16 | Classification manifests |
| [ISIC19](https://challenge.isic-archive.com/data/) | overlaps_with | ISIC17 | Classification manifests |
| [MedMNIST](https://arxiv.org/pdf/2010.14925) | reformatted_from | HAM10000 | DermaMNIST only |
| [MedMNIST](https://arxiv.org/pdf/2010.14925) | reformatted_from | HAM10000 | DermaMNIST only |
| [MedMNIST](https://arxiv.org/pdf/2010.14925) | reformatted_from | HAM10000 | DermaMNIST only |
| [ImageCLEF 2016](https://ceur-ws.org/Vol-1609/16090219.pdf) | merged_from | ImageCLEF 2015 | ImageCLEFmed annual editions |
| [ISIC19](https://challenge.isic-archive.com/data/) | overlaps_with | ISIC18 | Classification partitions only |
