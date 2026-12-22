# Identifier policy

The original revision, path and line identify imported occurrences. The ten normalized inventory fields identify frozen release candidates. Corrections layer onto these IDs. Dataset IDs from the original migration remain stable. Independent source IDs and immutable record keys define new entities unless the registry supplies explicit IDs. Identifiers use letters, numbers, underscores and hyphens.

Legacy family values are frozen in data/verified/legacy_families.json. The build emits old-to-current mappings for reassigned datasets. Editing a display title leaves keys unchanged. Use explicit task and subset IDs for longitudinal curation. The original generated task IDs retain the release, role and objective key.

After retiring an independent release, record the obsolete and active release IDs in data/verified/redirects.json, for example `{"old-id":"current-id"}`. Update evidence and lineage references before rebuilding. Only direct redirects to live cards are supported.

The page ownership manifest records SHA-256 digests under data/processed/generated.json. The renderer removes a stale page only when its digest still matches. An edited stale document survives. An edited live page blocks replacement. Resolve such a collision by moving the research content into docs and changing the template where appropriate. Keep original research outside generated paths.
