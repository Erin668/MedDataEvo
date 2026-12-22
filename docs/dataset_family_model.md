# Dataset families

A family groups datasets under a documented series. A dataset contains release candidates. Releases have task assertions and each task can have several subsets. Candidate releases remain separate even where one source URL serves multiple editions.

## Register a family

The [ISIC annual challenge archive](https://challenge.isic-archive.com/data/) identifies the 2016–2020 editions. The [family definition](../data/verified/families.json) enumerates their five dataset IDs. The [supporting claim](../data/verified/claims.json) targets f-isic-challenges at family scope and repeats the reviewed member set under verified_fields.members. The build verifies both sets and the evidence ID before accepting membership. Review the [crosswalk](../data/processed/family_crosswalk.json).

To propose a grouping in a disposable fixture, append `{"family_id":"f-example","name":"Example series","members":["fixture"]}` after registering the example dataset. Add an evidence_id referencing an active family claim to verify this grouping. A dataset belongs to one active family. Split definitions conservatively until the entire proposed set is supported. Unassigned datasets retain singleton provisional keys from the legacy registry or a stable dataset-derived fallback.

A family carries no presumption of patient overlap. Source duplication, shared samples and reannotation require separate evidence. Neither annual editions nor individual tasks absent from the inventory are synthesized.
