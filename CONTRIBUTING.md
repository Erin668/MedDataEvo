# Contributing evidence

Start with the [identifier policy](docs/identifier_policy.md) and [annotation protocol](docs/annotation_guidelines.md). Use the [verification workflow](docs/verification_workflow.md) for release corrections, conflict resolution and task definitions. Never match claims by title. Submit new sources through the [registry](docs/adding_new_datasets.md). Review [family assignments](docs/dataset_family_model.md) independently of release fields.

Keep source files, evidence IDs and historical dates immutable. Append superseding evidence for corrections. Include public citations and precise field scope. Do not include restricted records, credentials or patient data.

Run `make setup` once, then `make all`. On Windows use `python -m pip install -r requirements.txt`, `python scripts/pipeline.py` and `python -m unittest discover -s tests -v`. Inspect the review queue, coverage and generated diff. Edit scripts/*.in and renderer code for generated content. Include the updated page manifest and redirects where appropriate.
