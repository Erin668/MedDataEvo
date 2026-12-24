# Dataset Evolution Graph

[JSON](../../data/exports/evolution/all.json) · [GRAPHML](../../data/exports/evolution/all.graphml) · [SVG](../../assets/figures/evolution/all.svg) · [PDF](../../assets/figures/evolution/all.pdf) · [HTML](../../assets/figures/evolution/all.html)

The 7 case studies contain 111 resources or task views, 93 confirmed relationships and 6 candidate overlaps. Clinical independence is assessed separately from supervision. A new label, a fresh reading and a new patient encounter have different meanings.

1. [MIMIC-CXR and its derivatives](mimic.md) · [JSON](../../data/exports/evolution/mimic.json) · [GRAPHML](../../data/exports/evolution/mimic.graphml) · [SVG](../../assets/figures/evolution/mimic.svg) · [PDF](../../assets/figures/evolution/mimic.pdf) · [HTML](../../assets/figures/evolution/mimic.html)
2. [ISIC and HAM10000](isic.md) · [JSON](../../data/exports/evolution/isic.json) · [GRAPHML](../../data/exports/evolution/isic.graphml) · [SVG](../../assets/figures/evolution/isic.svg) · [PDF](../../assets/figures/evolution/isic.pdf) · [HTML](../../assets/figures/evolution/isic.html)
3. [Cholec80 and surgical video](cholec.md) · [JSON](../../data/exports/evolution/cholec.json) · [GRAPHML](../../data/exports/evolution/cholec.graphml) · [SVG](../../assets/figures/evolution/cholec.svg) · [PDF](../../assets/figures/evolution/cholec.pdf) · [HTML](../../assets/figures/evolution/cholec.html)
4. [Chest radiography across institutions](chest.md) · [JSON](../../data/exports/evolution/chest.json) · [GRAPHML](../../data/exports/evolution/chest.graphml) · [SVG](../../assets/figures/evolution/chest.svg) · [PDF](../../assets/figures/evolution/chest.pdf) · [HTML](../../assets/figures/evolution/chest.html)
5. [Chest CT from acquisition to derived supervision](ct.md) · [JSON](../../data/exports/evolution/ct.json) · [GRAPHML](../../data/exports/evolution/ct.graphml) · [SVG](../../assets/figures/evolution/ct.svg) · [PDF](../../assets/figures/evolution/ct.pdf) · [HTML](../../assets/figures/evolution/ct.html)
6. [Abdominal CT and the reuse of clinical observations](abdomen.md) · [JSON](../../data/exports/evolution/abdomen.json) · [GRAPHML](../../data/exports/evolution/abdomen.graphml) · [SVG](../../assets/figures/evolution/abdomen.svg) · [PDF](../../assets/figures/evolution/abdomen.pdf) · [HTML](../../assets/figures/evolution/abdomen.html)
7. [Brain MRI from repeated measurements to supervision](brain.md) · [JSON](../../data/exports/evolution/brain.json) · [GRAPHML](../../data/exports/evolution/brain.graphml) · [SVG](../../assets/figures/evolution/brain.svg) · [PDF](../../assets/figures/evolution/brain.pdf) · [HTML](../../assets/figures/evolution/brain.html)

## Frequency of transformations

The denominator is **59 distinct transformed targets**. Each target contributes at most once per category across all confirmed incoming edges. A target can contribute to several categories. Counts exclude standalone sources, selection-only links, redundant membership, overlaps and hypotheses. Multiple task views can belong to a single release.

| Transformation | MIMIC (n=5) | ISIC (n=4) | CHOLEC (n=6) | CHEST (n=14) | CT (n=12) | ABDOMEN (n=8) | BRAIN (n=10) | Total | Share | Cases represented |
|---|---|---|---|---|---|---|---|---|---|---|
| Annotation enrichment | 4 | 0 | 6 | 11 | 6 | 5 | 3 | 35 | 59.3% | 6 |
| Task reformulation | 4 | 1 | 5 | 10 | 8 | 1 | 3 | 32 | 54.2% | 7 |
| Benchmark construction | 1 | 4 | 0 | 6 | 7 | 3 | 6 | 27 | 45.8% | 6 |
| Dataset combination | 1 | 1 | 1 | 3 | 3 | 3 | 2 | 14 | 23.7% | 7 |
| Multimodal integration | 3 | 1 | 0 | 3 | 0 | 1 | 1 | 9 | 15.3% | 5 |
| Re-annotation | 2 | 0 | 0 | 4 | 1 | 1 | 0 | 8 | 13.6% | 4 |
| Synthetic annotation generation | 3 | 0 | 0 | 3 | 1 | 0 | 0 | 7 | 11.9% | 3 |
| Dataset expansion | 0 | 1 | 1 | 0 | 1 | 3 | 0 | 6 | 10.2% | 4 |
| Format conversion | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 5 | 8.5% | 5 |
| New clinical data collection | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0% | 0 |

Annotation enrichment and task reformulation occur most frequently in this sample. The [surgical case](cholec.md) illustrates their co-occurrence. A semantic mask changes the target of a workflow model and supplies information unavailable in a phase label. The [radiology case](mimic.md) shows that automated generation can coexist with richer supervision. In the [dermatology case](isic.md), a benchmark can reuse existing diagnoses or add clinical covariates without requiring new lesion acquisition.

The selection deliberately favours well-documented derivatives. No reviewed transformation establishes fresh patient acquisition for the derivative itself. Expanding a collection from an existing archive and acquiring fresh gaze measurements are distinct events. Zero counts indicate an evidence boundary. They cannot estimate prevalence in the full inventory. Related targets are statistically dependent and the results are descriptive.

The [chest radiography case](chest.md) reuses MIMIC-CXR identifiers from the first case. Case-specific exports include the shared inputs and only the edges assigned to the destination case. The combined graph counts each resource once. Unresolved edition mappings are excluded. For example, the NIH source of the RSNA challenge is documented, but the precise release label remains ambiguous. The graph therefore omits this mapping from transformation frequencies.

## Interpretation and reproducibility

These case networks are analytical groupings. They do not modify canonical family membership or promote a whole release to verified status. The directed graph stores symmetric relationships once with `directional=false`. Their stored order is arbitrary. For an ancestry analysis restrict traversal to confirmed directional inputs and distinguish filters, task views and membership from observation transfer. Unconnected editions retain independent documentation. A candidate edge cites the evidence motivating the question, which does not establish identity. No edge follows from dates alone.

Source IDs resolve to the reviewed publications or maintainer descriptions. Each edge records its evidentiary basis and URLs. Task names, capability descriptions and transformation codes are analytical interpretations. The MIMIC case extends the imported inventory with external resources. A blank inventory link indicates that no canonical ID has been asserted. GraphML stores lists and dictionaries as JSON strings and omits empty inventory IDs. JSON exposes nodes and edges directly. The offline HTML contains its own data and vector drawing.

Run `python scripts/pipeline.py` from the repository root after installing requirements. The build validates inventory references and regenerates the graphs, reports and statistics from the reviewed ledger without fetching clinical records. Use `python -m unittest discover -s tests -v` for the full suite.

The [chest CT case](ct.md) distinguishes patient recruitment, repeat scans, reprocessing and new targets on existing observations. Two paths to the same clinical scans in the radiomic feature comparison contribute once per transformation category.

## Operational definitions

| Type | Coding rule |
|---|---|
| New clinical data collection | Newly acquired patient imaging or procedures documented for a derivative. Reader studies count separately from acquisition. |
| Dataset expansion | Additional observations relative to a specified parent, including previously recorded material. |
| Re-annotation | A fresh reading of an existing clinical observation, including independently dictated interpretations. |
| Annotation enrichment | Additional target information or finer granularity on observations, including a new localization layer. |
| Task reformulation | A different prediction target or prediction unit. A change in input alone is insufficient. |
| Multimodal integration | A distinct linked signal such as gaze, audio or clinical covariates is introduced. |
| Synthetic annotation generation | Software generates labels, relations or questions. Generated pixels are not implied. |
| Dataset combination | Several documented source collections or partitions are assembled for the target. |
| Benchmark construction | An explicit evaluation protocol or challenge track is constructed. |
| Format conversion | Re-encoding or resizing existing observations into a standardized image representation. |

[Reviewed ledger](../../data/verified/evolution.json) · [Event-level counts](../../analysis/evolution/statistics.json)
