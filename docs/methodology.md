# Methods and audit definitions

## Source comparison

The JSON index is a secondary extraction from the same README. Agreement measures transcription fidelity. The independent parser preserves empty columns and inspects the label token before coercion. Rows are matched one-to-one by name and minimum disagreement across name, URL, year, dimension, modality, structure, scale, label, task and condition. Section, derived access instructions and display order are excluded. The upstream parser drops empty cells and maps any label without a Yes prefix to false. A shifted row therefore survives a normalized comparison. See the invalid_label flag and the preserved raw line. Three unlinked titles and URL whitespace require review.

## Units and identity

An occurrence is one row in one file. Source IDs bind the pinned revision, path and line. A release candidate groups exact ten-field copies. Confirmed redundancy counts extra inventory rows, never independent patients. Dataset and provisional family keys use case-folded whitespace-normalized names and exact URLs. A conflicting identity group contains multiple release signatures for that key. Shared names or links generate separate overlapping candidate groups. No such match establishes biological overlap or a verified relationship. Content-based IDs remain stable across rebuilds. Changed keys require an explicit crosswalk.

Tasks are scoped assertions. A subset requires a documented boundary. A relationship points from child to source, with symmetric overlap stored once. Verified links and suspected edges are separate. No missing link implies independence.

## Data model

The processed release table joins dataset, task, subsets, relationship and evidence tables by ID. original_metadata points to an evidence row. All original occurrences remain accessible through upstream_record_id. Null and omitted provenance mean unknown. Field states additionally distinguish reported, inferred, conflicting, explicitly_absent, not_applicable and verified_present. Confidence describes extraction support. Verification is field-specific. Administrative IDs and review notes are computed. No automatic rule establishes a verified fact.

Representation tokens follow dimension strings. Exact task tokens drive capability labels. Classification plus a positive label suggests sample labels. Explicit VQA suggests question–answer supervision. Other supervision remains unknown unless documented. Unknown axis codes are excluded from inference counts. Specialty proxies use section matches. The condition and anatomy indexes expose raw descriptors. No disease is inferred. Raw scale is a string with unresolved unit and split.

## Review and statistics

Unresolved counts releases with an unknown axis, invalid label, missing or unescaped URL, missing year, source disagreement, documented dimensionality discrepancy or shared name or URL. All releases remain in the manual queue until complete review. Inferred labels count non-unknown axis memberships. Multi-label cross-products contribute once per combination. Year tables omit undated releases and report missingness separately. No interpolation or pooling across units is used.

## Build design

The offline pipeline combines migration, normalization, classification, lineage and validation in one pass so intermediate targets share the same constraints. The publication module consumes these tables to produce exports, analyses, diagrams, Markdown and figures. JSON-form YAML vocabularies require no YAML dependency. The separate fetch command verifies each byte stream before replacing the pinned text files.
