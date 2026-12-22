# Contributing

Start with a release ID and consult the [annotation guide](docs/annotation_guidelines.md). Submit precise evidence in data/verified/claims.json for a unique inventory name. For ambiguous names, submit an issue with the release ID first. Keep suspected links in data/review/suspected.json. Never include patient data, download credentials or restricted samples.

Edit templates under scripts for generated front matter. Run `make all` and inspect the migration counts, evidence changes and documentation diff. For a new snapshot audit the upstream Git tree, schema and row formats before changing the pinned manifest. Keep earlier IDs in a crosswalk whenever a key changes.
