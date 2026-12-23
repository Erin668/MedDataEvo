# Chest CT datasets and the changing unit of supervision

[Verification register](chest_ct_verification_report.md) · [Chronology and directed graph](evolution/ct.md) · [Comparative analysis](evolution/README.md)

## From reader disagreement to selected targets

The [LIDC-IDRI archive](https://www.cancerimagingarchive.net/collection/lidc-idri/) describes 1,018 cases from 1,010 subjects. Four radiologists reviewed each case in two stages. The [consortium paper](https://pubmed.ncbi.nlm.nih.gov/21452728/) reports 7,371 lesions called a nodule by at least one reader. Among 2,669 lesions marked as nodules of at least 3 mm by one or more readers, 928 met that criterion for all four. A reference standard that retains disagreement supports analysis of reader variability. Collapsing the marks changes the estimand.

| Representation | Supervision and evaluation unit | Consequence |
|---|---|---|
| [LUNA16](https://luna16.grand-challenge.org/Data/) | 888 selected scans and 1,186 reference nodules requiring agreement from at least three readers | The [two tracks](https://pubmed.ncbi.nlm.nih.gov/28732268/) evaluate end-to-end detection or ranking on supplied candidates. The original 551,065 candidates cover 1,120 reference nodules. Candidate generation limits attainable sensitivity. |
| [DICOM-LIDC-IDRI-Nodules](https://www.cancerimagingarchive.net/analysis-result/dicom-lidc-idri-nodules/) | Volumetric reconstructions, DICOM segmentation objects and structured reports for characterized nodules | Conversion enables quantitative analysis. The number of DICOM objects does not measure lesion prevalence. |
| [NoduleMNIST3D](https://www.nature.com/articles/s41597-022-01721-8) | Normalized 28-voxel cubes along each axis, with ratings 1–2 and 4–5 as opposing classes | Excluding rating 3 changes the classification population. A reader rating cannot establish histological malignancy. |

The [2016 workshop](https://luna16.grand-challenge.org/program/), [2017 challenge paper](https://pubmed.ncbi.nlm.nih.gov/28732268/) and [2019 Zenodo v3 deposit](https://zenodo.org/records/3723295) describe different events. The first public deposit date remains unresolved. LUNA16 and NoduleMNIST3D trace back to LIDC. Their exact lesion intersection requires identifier mapping.

## From screening outcomes to correspondence

The [NLST trial](https://pubmed.ncbi.nlm.nih.gov/21714641/) randomized 53,454 participants, including 26,722 assigned to low-dose CT. The [TCIA collection](https://www.cancerimagingarchive.net/collection/nlst/) describes CT data for 26,254 participants. Its 73,116 studies and 203,099 series are nested observations. The two imported NLST imaging records are retained for provenance. Neither the radiography arm nor the histology subset supplies additional CT participants.

[Learn2Reg 2022](https://learn2reg.grand-challenge.org/learn2reg-2022/) evaluates spatial correspondence between examinations. [OncoReg](https://learn2reg.grand-challenge.org/oncoreg/) extended the intra-patient follow-up task with lesion annotations and evaluation. In a prospective comparison, all rounds for a participant should remain in the same partition unless the protocol explicitly evaluates within-person prediction.

## From a tumour signature to a thoracic compartment

The [2014 radiomics study](https://www.nature.com/articles/ncomms5006) linked image features to prognosis and gene expression across cohorts. [Lung1](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) contains 422 patients with pretreatment CT and tumour contours. [Lung3](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-genomics/) contains 89 surgical patients. The [multiple delineation cohort](https://www.cancerimagingarchive.net/collection/nsclc-radiomics-interobserver1/) includes 22 patients, with five readers providing contours for 21. Publication in the same analysis establishes no derivation among these cohorts.

[PleThora](https://www.cancerimagingarchive.net/analysis-result/plethora/) extended Lung1 with bilateral cavity masks for 402 scans. Its effusion table lists 172 files for 78 subjects. A missing effusion annotation cannot be interpreted as a negative label without checking the reading protocol. The derivative changes the target anatomy without adding an independent patient population.

## Repeated acquisition, repeated inference and repeated reconstruction

[RIDER](https://www.cancerimagingarchive.net/collection/rider-lung-ct/) provides same-day repeat acquisitions. Its [segmentation extension](https://www.cancerimagingarchive.net/analysis-result/rider-lungct-seg/) covers 31 of 32 patients. [QIN-LungCT-Seg](https://www.cancerimagingarchive.net/analysis-result/qin-lungct-seg/) describes 52 tumour volumes with nine algorithmic segmentations each. The original 468 outputs differ from the 378 objects listed in version 3, which excludes the Stanford subset. This limits exact replication from that version.

[ImageCLEF 2018](https://www.imageclef.org/2018/tuberculosis) explicitly identifies repeat scans and additional patients for tuberculosis typing relative to [2017](https://www.imageclef.org/2017/tuberculosis). By contrast, [CT-RATE](https://huggingface.co/datasets/ibrahimhamamci/CT-RATE) expands 25,692 volumes to 50,188 through reconstructions from 21,304 patients. Distinct reconstruction kernels can provide multiple views of an acquisition. [INSPECT](https://som-shahlab.github.io/inspect-website/) links angiography, reports and longitudinal records to support diagnosis and prognosis. These resources illustrate separate changes in acquisition, representation and clinical context.

## Cohort reuse and evaluation design

[LoDoPaB-CT](https://www.nature.com/articles/s41597-021-00893-z) derives simulated low-photon measurements from existing CT images. The [radiomic feature comparison](https://www.cancerimagingarchive.net/analysis-result/radiomic-feature-standards/) identifies ten LIDC examinations previously used in the QIN experiment. The two source paths converge on the same observations. [LUAD-CT-Survival](https://wiki.cancerimagingarchive.net/pages/viewpage.action?pageId=24284406) documents three subjects from LungCT-Diagnosis and 37 from QIN Lung CT. Selecting the extreme survival quartiles creates a classification problem with a narrower population than a full-cohort time-to-event study.

[StructSeg tasks 3 and 4](https://structseg2019.grand-challenge.org/) use the same 50 training patients for organ and tumour contours. This supports evaluation across targets but does not establish independent validation cohorts. Test identifiers remain unresolved.

## Limits

The graph samples documented transformations. It cannot estimate the frequency of reuse in all thoracic imaging. No patient-level linkage was performed. Records without reliable version, access or anatomical evidence remain open in the register.
