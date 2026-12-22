# Release dictionary

| Field | JSON type | Populated |
|---|---|---|
| dataset_id | string | 1124 |
| dataset_name | string | 1124 |
| aliases | array, null | 1 |
| dataset_family_id | string | 1124 |
| release_id | string | 1124 |
| version | string, null | 3 |
| release_year | integer, null | 1096 |
| data_collection_period | string, null | 0 |
| institution | string, null | 3 |
| country | string, null | 1 |
| homepage_url | string, null | 34 |
| paper_url | string, null | 26 |
| doi | string, null | 2 |
| download_url | string, null | 0 |
| medical_specialty | array, null | 202 |
| anatomical_region | array, null | 25 |
| organ | array, null | 515 |
| disease | array, null | 25 |
| clinical_procedure | array, null | 1 |
| imaging_modality | array, null | 718 |
| acquisition_method | string, null | 2 |
| input_structure | string, null | 45 |
| output_structure | string, null | 35 |
| sample_representation | string, null | 21 |
| dimensionality | string, null | 1124 |
| data_format | string, null | 4 |
| paired_modalities | array, null | 1 |
| temporal_information | string, null | 0 |
| longitudinal_information | string, null | 2 |
| number_of_patients | integer, null | 3 |
| number_of_studies | integer, null | 2 |
| number_of_images | integer, null | 11 |
| number_of_volumes | integer, null | 0 |
| number_of_videos | integer, null | 2 |
| number_of_frames | integer, null | 1 |
| number_of_qa_pairs | integer, null | 1 |
| duration_hours | number, null | 0 |
| image_resolution | string, null | 1 |
| video_fps | number, null | 0 |
| annotation_type | array, null | 35 |
| annotation_granularity | string, null | 34 |
| annotation_source | string, null | 2 |
| annotation_method | string, null | 3 |
| expert_verified | boolean, null | 0 |
| number_of_annotators | integer, null | 0 |
| inter_annotator_agreement | string, null | 0 |
| reasoning_available | boolean, null | 0 |
| evidence_available | boolean, null | 0 |
| original_tasks | array, null | 35 |
| subsequent_tasks | array, null | 29 |
| potential_applications | array, null | 0 |
| target_capabilities | array | 1124 |
| learning_paradigms | array, null | 0 |
| representative_models | array, null | 0 |
| parent_datasets | array, null | 5 |
| derived_datasets | array, null | 4 |
| newly_added_information | string, null | 5 |
| dataset_evolution_type | string, null | 5 |
| original_data_source | string, null | 13 |
| historical_significance | string, null | 0 |
| first_documented_model_usage | string, null | 0 |
| official_split | boolean, null | 6 |
| patient_level_split | boolean, null | 0 |
| multi_center | boolean, null | 0 |
| external_test_set | boolean, null | 0 |
| overlap_status | string, null | 3 |
| access_type | string, null | 849 |
| licence | string, null | 25 |
| licence_url | string, null | 3 |
| last_verified | string, null | 48 |
| verification_status | string, null | 1124 |
| upstream_record_id | array, null | 1124 |
| upstream_url | string, null | 1124 |
| original_metadata | string, null | 1124 |
| evidence_sources | array, null | 1124 |
| field_level_provenance | object | 1124 |
| extraction_method | string, null | 1124 |
| confidence | string, null | 1124 |
| review_notes | string, null | 1124 |
| representation | array | 1124 |
| supervision | array | 1124 |
| reported_scale | string, null | 1124 |
| reported_task | string, null | 1124 |
| reported_anatomy | string, null | 1124 |
| reported_condition | string, null | 1124 |
| reported_label | boolean, null | 1123 |
| reported_modality | string, null | 1124 |
| publication_year | integer, null | 30 |

See [coverage](coverage.md), [verification rules](verification_workflow.md) and [identifier policy](identifier_policy.md). Join release.dataset_id to dataset and dataset.dataset_family_id to family.family_id. Join task.release_id and subsets.task_id for finer scopes. verified/claims.json contains dated source assertions. processed/assertions.json preserves active values and history at each scope. The release provenance baseline retains pre-correction values. A conflicting scalar is withheld, with an unknown code for an axis or the inventory title for display.
