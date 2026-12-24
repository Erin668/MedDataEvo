# Evolution-oriented metadata audit

[Methods](evolution_metadata_methodology.md) · [Selection bias](analysis_selection_bias.md) · [Gap audit](../data/exports/phase3a_gap_audit.csv) · [Verification queue](../data/exports/phase3a_verification_queue.csv) · [Outstanding evidence](../data/exports/remaining_evidence_gaps.csv)

The recalculated comparator is `2398aa0053dcd3d5636d0da1a339bdff62a743d3`. It contains 1143 candidate releases, 1143 screenings by unique ID, 112 verified inventory relationships and 7 case studies. The current inventory comprises 1143 releases. 101 new field assertions accompany a combined review of dates, task bindings, source access and evidence across 159 targeted release records. All records were evaluated under the existing gates.

| Analysis | Baseline | Current | Difference |
|---|---|---|---|
| representation | 60 | 123 | 63 |
| supervision | 34 | 102 | 68 |
| objective | 32 | 109 | 77 |
| scale | 120 | 146 | 26 |
| reuse | 43 | 55 | 12 |
| all_three | 27 | 92 | 65 |
| any_analysis | 155 | 226 | 71 |

| Verification state | Baseline | Current |
|---|---|---|
| partial | 950 | 952 |
| requires_manual_review | 142 | 139 |
| unverified | 48 | 48 |
| verified | 3 | 4 |

| Gap category | Releases |
|---|---|
| A | 92 |
| B | 48 |
| C | 31 |
| D | 356 |
| E | 452 |
| F | 164 |
| G | 0 |

The [eligible release table](../data/exports/evolution_ready_releases.csv) includes any eligible analysis. The [task table](../data/exports/evolution_ready_tasks.csv) contains 150 resolved representations on eligible releases. The [complete original task audit](../data/exports/phase3a_task_audit.csv) retains unresolved objectives. 63 releases have explicitly distinguished availability events. Only 52 jointly eligible releases also have separately supported availability dates. A verified release year alone does not establish first public access.

For example, the [MIMIC-CXR version record](https://physionet.org/content/mimic-cxr/2.0.0/) separates the clinical observation period from version publication. The [TotalSegmentator MRI archive](https://zenodo.org/records/22688334) describes version 3. Its update date and annotation inventory cannot be backdated to the first version.

### Research implications

The [LiTS calendar](https://competitions.codalab.org/competitions/17094) places the initial training batch before the 2017 event. The [CT-ORG archive](https://www.cancerimagingarchive.net/collection/ct-org/) distinguishes the common organ labels from optional brain annotations. The [BraTS 2018 protocol](https://www.med.upenn.edu/cbica/brats2018/data.html) restricts survival information to a subset. These differences affect temporal attribution, observability and target availability. Eligible records remain subject to task-specific restrictions.

There are 1143 resumable reviews, including secondary gaps on otherwise eligible records. Some pages are unavailable, describe a different edition or establish an archive collection without establishing its learning sample. Evidence is preserved in the [assertion register](../data/verified/claims.json) and [structured database](../data/processed/evolution_metadata.json).
