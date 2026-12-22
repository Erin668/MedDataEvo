# Register an independent source

Keep the original snapshot immutable. Edit [the registry](../data/sources/registry.json). The following entries illustrate a synthetic, isolated test inventory. Replace the URLs, keys and evidence before contributing.

```json
[
 {"source_id":"manual","source_url":"https://example.invalid/catalog",
  "records":[{"key":"first","name":"Example dataset","dataset_id":"fixture","release_id":"v1"},
             {"key":"second","name":"Example dataset","dataset_id":"fixture","release_id":"v2"}]}
]
```

Supply key and name for each record. Optional url, year, dim, modality, structure, samples, label, task and diseases follow the inventory conventions. Use strings for textual fields, a Boolean for label and omit missing fields. Preserve all received fields. Stable keys can generate both IDs. Explicit dataset_id groups releases. Source and row keys identify each occurrence independently.

For additional pinned catalogs, place a JSON array of records in data/sources. Use an entry such as `{"source_id":"catalog-v1","source_url":"https://example.invalid/v1","path":"v1.json","sha256":"REPLACE_WITH_DIGEST"}`. Calculate the digest with `python -c "import hashlib,pathlib; print(hashlib.sha256(pathlib.Path('data/sources/v1.json').read_bytes()).hexdigest())"`. Register each immutable snapshot with a unique source ID. Matching names never trigger merging.

## Register a derivative

After registering both endpoints, create a [release claim](verification_workflow.md) targeting the child ID. Add `"relationship":{"relationship_type":"derived_from","target_release_id":"v1","newly_added_information":"Documented addition"}` to the v2 fixture claim. The evidence must explicitly identify both releases and the transformation. For a relationship alone use an empty verified_fields object. A suspected relationship goes into data/review/suspected.json. Confirm the edge in [lineage](../lineage/README.md) and check that no other release acquired it.

Run the build and tests. Compare original_releases, independent_releases, independent_datasets and releases in [statistics](../data/processed/statistics.json). Do not commit synthetic fixtures to the production registry.
