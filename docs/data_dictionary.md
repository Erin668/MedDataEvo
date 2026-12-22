# Release dictionary

| Field | JSON type | Populated |
|---|---|---|
| dataset_id | string | 1124 |
| dataset_name | string | 1124 |
| aliases | array, null | 0 |
| dataset_family_id | string | 1124 |
| release_id | string | 1124 |
| version | string, null | 0 |
| release_year | integer, null | 1093 |
| data_collection_period | string, null | 0 |
| institution | string, null | 1 |
| country | string, null | 0 |
| homepage_url | string, null | 0 |
| paper_url | string, null | 4 |
| doi | string, null | 0 |
| download_url | string, null | 0 |
| medical_specialty | array, null | 195 |
| anatomical_region | array, null | 0 |
| organ | array, null | 514 |
| disease | array, null | 0 |
| clinical_procedure | array, null | 1 |
| imaging_modality | array, null | 698 |
| acquisition_method | string, null | 0 |
| input_structure | string, null | 8 |
| output_structure | string, null | 7 |
| sample_representation | string, null | 7 |
| dimensionality | string, null | 1124 |
| data_format | string, null | 2 |
| paired_modalities | array, null | 0 |
| temporal_information | string, null | 0 |
| longitudinal_information | string, null | 0 |
| number_of_patients | integer, null | 0 |
| number_of_studies | integer, null | 0 |
| number_of_images | integer, null | 2 |
| number_of_volumes | integer, null | 0 |
| number_of_videos | integer, null | 2 |
| number_of_frames | integer, null | 1 |
| number_of_qa_pairs | integer, null | 1 |
| duration_hours | number, null | 0 |
| image_resolution | string, null | 0 |
| video_fps | number, null | 0 |
| annotation_type | array, null | 7 |
| annotation_granularity | string, null | 6 |
| annotation_source | string, null | 0 |
| annotation_method | string, null | 2 |
| expert_verified | boolean, null | 0 |
| number_of_annotators | integer, null | 0 |
| inter_annotator_agreement | string, null | 0 |
| reasoning_available | boolean, null | 0 |
| evidence_available | boolean, null | 0 |
| original_tasks | array, null | 4 |
| subsequent_tasks | array, null | 0 |
| potential_applications | array, null | 0 |
| target_capabilities | array | 1124 |
| learning_paradigms | array, null | 0 |
| representative_models | array, null | 0 |
| parent_datasets | array, null | 3 |
| derived_datasets | array, null | 3 |
| newly_added_information | string, null | 4 |
| dataset_evolution_type | string, null | 4 |
| original_data_source | string, null | 0 |
| historical_significance | string, null | 0 |
| first_documented_model_usage | string, null | 0 |
| official_split | boolean, null | 0 |
| patient_level_split | boolean, null | 0 |
| multi_center | boolean, null | 0 |
| external_test_set | boolean, null | 0 |
| overlap_status | string, null | 0 |
| access_type | string, null | 824 |
| licence | string, null | 0 |
| licence_url | string, null | 0 |
| last_verified | string, null | 8 |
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

See [coverage](coverage.md), [verification rules](verification_workflow.md) and [identifier policy](identifier_policy.md). Join release.dataset_id to dataset and dataset.dataset_family_id to family.family_id. Join task.release_id and subsets.task_id for finer scopes. verified/claims.json contains dated source assertions. processed/assertions.json preserves active values and history at each scope. The release provenance baseline retains pre-correction values. A conflicting scalar is withheld, with an unknown code for an axis or the inventory title for display.
