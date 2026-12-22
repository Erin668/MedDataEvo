# Verification workflow

## Target one entity

Find the identifier in data/processed and check the source row, edition and split. Set verification_scope to family, dataset, release, task or subset. Names are display values. Submit a separate immutable evidence_id for each source and target. Only release assertions project into the release table. Other scopes have their own effective field maps in [assertions](../data/processed/assertions.json). Family membership also requires an explicit member list.

## Verify or correct a release

This excerpt illustrates the existing frame correction from [Hong et al.](https://arxiv.org/abs/2012.12453). Consult [the complete entry](../data/verified/claims.json) before contributing. Do not submit this excerpt twice.

```json
{
  "evidence_id": "example-frames",
  "verification_scope": "release",
  "target_id": "r-63b8064da6b410a6",
  "verified_at": "2026-12-22",
  "source_url": "https://arxiv.org/abs/2012.12453",
  "source_type": "publication",
  "source_title": "CholecSeg8k",
  "verification_method": "Read the abstract and check the measurement unit",
  "verified_fields": {"number_of_frames": 8080, "dimensionality": "2D"},
  "evidence_description": "The authors extracted 8,080 frames from video clips."
}
```

For a correction, retain the original source and append a new claim. Correct the measurement field with its documented unit. The inventory scale remains visible. Never set an unavailable count to zero. For a provisional crosswalk set provisional to true. Only provisional evidence permits a null date. Cite the real review date in ISO format. Rebuilds never set dates from the system clock.

## Resolve disagreement

Two active verified values for one target and field cause a conflict, even if one is newer. A third review can append a claim containing `"supersedes": ["ev-first", "ev-second"]` alongside the adjudicated field and decision rationale. The two identifiers here are illustrative. Only shared fields retire. Unrelated fields remain active. Cycles, cross-target replacement and invalid references fail. History retains superseded values. Check the baseline and history in release.field_level_provenance, then review [coverage](coverage.md).

## Release status

1. Conflicting applies when active release assertions disagree. Conflicting measurements are excluded from effective analyses.
2. Verified requires verified dataset_name, release_year, homepage_url, licence, access_type, sample_representation, representation, supervision, target_capabilities and original_tasks, with no open flags. This is the core review threshold. Optional fields may still be unknown.
3. Partial means at least one independently verified release field below that threshold.
4. Provisional indicates a candidate source match without verified release fields.
5. Requires manual review indicates inventory issues without active release claims.
6. Unverified means no active claims or specific flags.

All releases below the threshold remain in the queue. Family verification has no effect on this threshold. The latest active verified field date determines last_verified. Corrections leave earlier dates in the evidence history.

## Add a task and two subsets

These synthetic examples belong only in a disposable test checkout with v1 registered. Replace all placeholders and URLs with documented facts for real work. Append to data/verified/tasks.json and data/verified/subsets.json respectively.

```json
{"task_id":"t1","release_id":"v1","objective":"Example objective","status":"original","source":"https://example.invalid/task"}
```

```json
[
 {"subset_id":"s1","release_id":"v1","task_id":"t1","name":"Training","evidence_url":"https://example.invalid/task"},
 {"subset_id":"s2","release_id":"v1","task_id":"t1","name":"Test","evidence_url":"https://example.invalid/task"}
]
```

Use subset_ids for the full list. subset_id is a compatibility pointer to the first item. Supply a task- or subset-scoped assertion for additional verified fields. Run the [contributor checks](../CONTRIBUTING.md).
