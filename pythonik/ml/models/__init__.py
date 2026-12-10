"""Contains all the data models used in inputs/outputs"""

from .asset_version_schema import AssetVersionSchema
from .base_query_params_schema import BaseQueryParamsSchema
from .bulk_action_schema import BulkActionSchema
from .bulk_action_schema_object_type import BulkActionSchemaObjectType
from .bulk_confirm_person_schema import BulkConfirmPersonSchema
from .bulk_delete_persons_by_ids_schema import BulkDeletePersonsByIdsSchema
from .bulk_delete_persons_by_versions_schema import BulkDeletePersonsByVersionsSchema
from .bulk_delete_persons_schema import BulkDeletePersonsSchema
from .bulk_face_extract_schema import BulkFaceExtractSchema
from .bulk_face_extract_schema_object_type import BulkFaceExtractSchemaObjectType
from .bulk_face_status_update_result_schema import BulkFaceStatusUpdateResultSchema
from .bulk_face_status_update_schema import BulkFaceStatusUpdateSchema
from .bulk_face_status_update_schema_status import BulkFaceStatusUpdateSchemaStatus
from .bulk_metadata_filling_schema import BulkMetadataFillingSchema
from .bulk_metadata_filling_schema_object_type import (
    BulkMetadataFillingSchemaObjectType,
)
from .bulk_person_by_asset_and_version import BulkPersonByAssetAndVersion
from .bulk_person_by_asset_and_version_list_schema import (
    BulkPersonByAssetAndVersionListSchema,
)
from .bulk_person_by_asset_and_version_schema import BulkPersonByAssetAndVersionSchema
from .bulk_reindex_persons_schema import BulkReindexPersonsSchema
from .change_person_instance_schema import ChangePersonInstanceSchema
from .check_persons_status_schema import CheckPersonsStatusSchema
from .cleanup_finding import CleanupFinding
from .cleanup_finding_decision_type_0 import CleanupFindingDecisionType0
from .cleanup_finding_evidence_type_0 import CleanupFindingEvidenceType0
from .cleanup_finding_list_schema import CleanupFindingListSchema
from .cleanup_finding_ref_schema import CleanupFindingRefSchema
from .cleanup_finding_ref_schema_kind import CleanupFindingRefSchemaKind
from .cleanup_finding_schema import CleanupFindingSchema
from .cleanup_finding_schema_decision_type_0 import CleanupFindingSchemaDecisionType0
from .cleanup_finding_schema_evidence_type_0 import CleanupFindingSchemaEvidenceType0
from .cleanup_findings_query_params_schema import CleanupFindingsQueryParamsSchema
from .cleanup_findings_query_params_schema_kind import (
    CleanupFindingsQueryParamsSchemaKind,
)
from .cleanup_run import CleanupRun
from .cleanup_run_counts_type_0 import CleanupRunCountsType0
from .cleanup_run_list_schema import CleanupRunListSchema
from .cleanup_run_metrics_type_0 import CleanupRunMetricsType0
from .cleanup_run_schema import CleanupRunSchema
from .cleanup_run_schema_counts_type_0 import CleanupRunSchemaCountsType0
from .cleanup_run_schema_metrics_type_0 import CleanupRunSchemaMetricsType0
from .copy_persons_schema import CopyPersonsSchema
from .create_person_schema import CreatePersonSchema
from .delete_face_recognition_assets_by_asset_id_persons_bulk_response_default import (
    DeleteFaceRecognitionAssetsByAssetIdPersonsBulkResponseDefault,
)
from .delete_face_recognition_persons_bulk_delete_response_default import (
    DeleteFaceRecognitionPersonsBulkDeleteResponseDefault,
)
from .delete_face_recognition_persons_by_person_id_assets_by_asset_id_versions_by_version_id_response_default import (
    DeleteFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdResponseDefault,
)
from .delete_face_recognition_persons_by_person_id_bulk_response_default import (
    DeleteFaceRecognitionPersonsByPersonIdBulkResponseDefault,
)
from .delete_face_recognition_persons_by_person_id_response_default import (
    DeleteFaceRecognitionPersonsByPersonIdResponseDefault,
)
from .delete_person import DeletePerson
from .delete_person_by_version import DeletePersonByVersion
from .delete_person_by_version_schema import DeletePersonByVersionSchema
from .delete_person_schema import DeletePersonSchema
from .different_people_decision_schema import DifferentPeopleDecisionSchema
from .embedding_base_schema import EmbeddingBaseSchema
from .embedding_base_schema_type import EmbeddingBaseSchemaType
from .embedding_by_face_schema import EmbeddingByFaceSchema
from .embedding_by_face_schema_type import EmbeddingByFaceSchemaType
from .embedding_by_person_schema import EmbeddingByPersonSchema
from .embedding_by_person_schema_type import EmbeddingByPersonSchemaType
from .embedding_by_status_schema import EmbeddingByStatusSchema
from .embedding_by_status_schema_status import EmbeddingByStatusSchemaStatus
from .embedding_by_status_schema_type import EmbeddingByStatusSchemaType
from .embedding_schema import EmbeddingSchema
from .embedding_schema_status import EmbeddingSchemaStatus
from .embedding_schema_type import EmbeddingSchemaType
from .face import Face
from .face_base_schema import FaceBaseSchema
from .face_base_schema_status import FaceBaseSchemaStatus
from .face_by_asset_and_version_schema import FaceByAssetAndVersionSchema
from .face_by_asset_and_version_schema_status import FaceByAssetAndVersionSchemaStatus
from .face_by_person_schema import FaceByPersonSchema
from .face_by_person_schema_status import FaceByPersonSchemaStatus
from .face_decision_schema import FaceDecisionSchema
from .face_decision_schema_decision import FaceDecisionSchemaDecision
from .face_landmark_schema import FaceLandmarkSchema
from .face_list_schema import FaceListSchema
from .face_quality_components_type_0 import FaceQualityComponentsType0
from .face_schema import FaceSchema
from .face_schema_quality_components_type_0 import FaceSchemaQualityComponentsType0
from .face_schema_status import FaceSchemaStatus
from .face_status import FaceStatus
from .face_status_update_schema import FaceStatusUpdateSchema
from .face_status_update_schema_status import FaceStatusUpdateSchemaStatus
from .get_face_recognition_assets_by_asset_id_versions_by_version_id_persons_response_default import (
    GetFaceRecognitionAssetsByAssetIdVersionsByVersionIdPersonsResponseDefault,
)
from .get_face_recognition_cleanup_runs_by_run_id_findings_response_default import (
    GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault,
)
from .get_face_recognition_cleanup_runs_by_run_id_response_default import (
    GetFaceRecognitionCleanupRunsByRunIdResponseDefault,
)
from .get_face_recognition_cleanup_runs_response_default import (
    GetFaceRecognitionCleanupRunsResponseDefault,
)
from .get_face_recognition_persons_by_person_id_cleanup_decisions_response_default import (
    GetFaceRecognitionPersonsByPersonIdCleanupDecisionsResponseDefault,
)
from .get_face_recognition_persons_by_person_id_cleanup_findings_response_default import (
    GetFaceRecognitionPersonsByPersonIdCleanupFindingsResponseDefault,
)
from .get_face_recognition_persons_by_person_id_faces_by_face_id_image_url_response_default import (
    GetFaceRecognitionPersonsByPersonIdFacesByFaceIdImageUrlResponseDefault,
)
from .get_face_recognition_persons_by_person_id_response_default import (
    GetFaceRecognitionPersonsByPersonIdResponseDefault,
)
from .get_face_recognition_persons_by_person_id_versions_response_default import (
    GetFaceRecognitionPersonsByPersonIdVersionsResponseDefault,
)
from .get_face_recognition_persons_response_default import (
    GetFaceRecognitionPersonsResponseDefault,
)
from .get_metadata_filling_assets_by_asset_id_versions_by_version_id_state_response_default import (
    GetMetadataFillingAssetsByAssetIdVersionsByVersionIdStateResponseDefault,
)
from .get_metadata_filling_playground_runs_by_run_id_response_default import (
    GetMetadataFillingPlaygroundRunsByRunIdResponseDefault,
)
from .get_metadata_filling_proposals_assets_by_asset_id_versions_by_version_id_response_default import (
    GetMetadataFillingProposalsAssetsByAssetIdVersionsByVersionIdResponseDefault,
)
from .get_metadata_filling_proposals_by_job_id_response_default import (
    GetMetadataFillingProposalsByJobIdResponseDefault,
)
from .jobs_priority_schema import JobsPrioritySchema
from .jobs_state_schema import JobsStateSchema
from .jobs_state_schema_action import JobsStateSchemaAction
from .keep_together_decision_schema import KeepTogetherDecisionSchema
from .list_objects_schema import ListObjectsSchema
from .llm_metadata_job_schema import LLMMetadataJobSchema
from .merge_decision_result_schema import MergeDecisionResultSchema
from .metadata_filling_playground_run_schema import MetadataFillingPlaygroundRunSchema
from .metadata_filling_playground_run_schema_selected_context_parts_type_0 import (
    MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0,
)
from .metadata_filling_playground_run_schema_status import (
    MetadataFillingPlaygroundRunSchemaStatus,
)
from .metadata_filling_playground_run_schema_unknown_reasons_type_0 import (
    MetadataFillingPlaygroundRunSchemaUnknownReasonsType0,
)
from .metadata_filling_playground_schema import MetadataFillingPlaygroundSchema
from .metadata_filling_playground_schema_prompt_overrides_type_0 import (
    MetadataFillingPlaygroundSchemaPromptOverridesType0,
)
from .metadata_filling_proposal_by_asset_query_params_schema import (
    MetadataFillingProposalByAssetQueryParamsSchema,
)
from .metadata_filling_proposal_schema import MetadataFillingProposalSchema
from .metadata_filling_proposal_schema_review_status import (
    MetadataFillingProposalSchemaReviewStatus,
)
from .metadata_filling_proposal_schema_unknown_reasons_type_0 import (
    MetadataFillingProposalSchemaUnknownReasonsType0,
)
from .metadata_filling_response_schema import MetadataFillingResponseSchema
from .metadata_filling_response_schema_metadata_values_type_0 import (
    MetadataFillingResponseSchemaMetadataValuesType0,
)
from .metadata_filling_schema import MetadataFillingSchema
from .ml_detection_queue_record_schema import MLDetectionQueueRecordSchema
from .patch_face_recognition_persons_by_person_id_response_default import (
    PatchFaceRecognitionPersonsByPersonIdResponseDefault,
)
from .person import Person
from .person_assets_versions_list_schema import PersonAssetsVersionsListSchema
from .person_by_asset_and_version import PersonByAssetAndVersion
from .person_by_asset_and_version_in_admin import PersonByAssetAndVersionInAdmin
from .person_by_asset_and_version_in_admin_schema import (
    PersonByAssetAndVersionInAdminSchema,
)
from .person_by_asset_and_version_in_admin_schema_status import (
    PersonByAssetAndVersionInAdminSchemaStatus,
)
from .person_by_asset_and_version_in_admin_status import (
    PersonByAssetAndVersionInAdminStatus,
)
from .person_by_asset_and_version_list_schema import PersonByAssetAndVersionListSchema
from .person_by_asset_and_version_schema import PersonByAssetAndVersionSchema
from .person_by_asset_and_version_schema_status import (
    PersonByAssetAndVersionSchemaStatus,
)
from .person_by_asset_and_version_status import PersonByAssetAndVersionStatus
from .person_instances_query_params_schema import PersonInstancesQueryParamsSchema
from .person_list_schema import PersonListSchema
from .person_list_schema_facets_type_0 import PersonListSchemaFacetsType0
from .person_review_decision import PersonReviewDecision
from .person_review_decision_list_schema import PersonReviewDecisionListSchema
from .person_review_decision_schema import PersonReviewDecisionSchema
from .person_schema import PersonSchema
from .person_schema_status import PersonSchemaStatus
from .person_status import PersonStatus
from .persons_query_params_schema import PersonsQueryParamsSchema
from .post_face_recognition_bulk_extract_response_default import (
    PostFaceRecognitionBulkExtractResponseDefault,
)
from .post_face_recognition_cleanup_findings_by_run_id_by_kind_by_finding_id_dismiss_response_default import (
    PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault,
)
from .post_face_recognition_embeddings_by_embedding_id_reindex_response_default import (
    PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault,
)
from .post_face_recognition_embeddings_reindex_response_default import (
    PostFaceRecognitionEmbeddingsReindexResponseDefault,
)
from .post_face_recognition_extract_assets_by_asset_id_versions_by_version_id_response_default import (
    PostFaceRecognitionExtractAssetsByAssetIdVersionsByVersionIdResponseDefault,
)
from .post_face_recognition_persons_by_person_id_assets_by_asset_id_versions_by_version_id_change_person_response_default import (
    PostFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdChangePersonResponseDefault,
)
from .post_face_recognition_persons_by_person_id_assets_by_asset_id_versions_by_version_id_confirm_person_response_default import (
    PostFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdConfirmPersonResponseDefault,
)
from .post_face_recognition_persons_by_person_id_cleanup_decisions_different_people_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsDifferentPeopleResponseDefault,
)
from .post_face_recognition_persons_by_person_id_cleanup_decisions_faces_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsFacesResponseDefault,
)
from .post_face_recognition_persons_by_person_id_cleanup_decisions_keep_together_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault,
)
from .post_face_recognition_persons_by_person_id_cleanup_decisions_same_person_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsSamePersonResponseDefault,
)
from .post_face_recognition_persons_by_person_id_cleanup_decisions_split_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsSplitResponseDefault,
)
from .post_face_recognition_persons_by_person_id_confirm_person_response_default import (
    PostFaceRecognitionPersonsByPersonIdConfirmPersonResponseDefault,
)
from .post_face_recognition_persons_by_person_id_merge_by_new_person_id_response_default import (
    PostFaceRecognitionPersonsByPersonIdMergeByNewPersonIdResponseDefault,
)
from .post_face_recognition_persons_by_person_id_reindex_response_default import (
    PostFaceRecognitionPersonsByPersonIdReindexResponseDefault,
)
from .post_face_recognition_persons_by_person_id_update_and_confirm_response_default import (
    PostFaceRecognitionPersonsByPersonIdUpdateAndConfirmResponseDefault,
)
from .post_face_recognition_persons_reindex_response_default import (
    PostFaceRecognitionPersonsReindexResponseDefault,
)
from .post_metadata_filling_assets_by_asset_id_versions_by_version_id_response_default import (
    PostMetadataFillingAssetsByAssetIdVersionsByVersionIdResponseDefault,
)
from .post_metadata_filling_bulk_response_default import (
    PostMetadataFillingBulkResponseDefault,
)
from .post_metadata_filling_playground_views_by_view_id_assets_by_asset_id_response_default import (
    PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault,
)
from .post_metadata_filling_proposals_by_job_id_accept_response_default import (
    PostMetadataFillingProposalsByJobIdAcceptResponseDefault,
)
from .post_metadata_filling_proposals_by_job_id_discard_response_default import (
    PostMetadataFillingProposalsByJobIdDiscardResponseDefault,
)
from .post_metadata_filling_proposals_by_job_id_regenerate_response_default import (
    PostMetadataFillingProposalsByJobIdRegenerateResponseDefault,
)
from .post_metadata_filling_proposals_by_parent_job_id_bulk_accept_response_default import (
    PostMetadataFillingProposalsByParentJobIdBulkAcceptResponseDefault,
)
from .post_metadata_filling_proposals_by_parent_job_id_bulk_discard_response_default import (
    PostMetadataFillingProposalsByParentJobIdBulkDiscardResponseDefault,
)
from .post_search_criteria_face_recognition_bulk_extract_response_default import (
    PostSearchCriteriaFaceRecognitionBulkExtractResponseDefault,
)
from .post_search_criteria_metadata_filling_bulk_response_default import (
    PostSearchCriteriaMetadataFillingBulkResponseDefault,
)
from .put_face_recognition_change_person_jobs_state_response_default import (
    PutFaceRecognitionChangePersonJobsStateResponseDefault,
)
from .put_face_recognition_jobs_priority_response_default import (
    PutFaceRecognitionJobsPriorityResponseDefault,
)
from .put_face_recognition_jobs_state_response_default import (
    PutFaceRecognitionJobsStateResponseDefault,
)
from .put_face_recognition_persons_by_person_id_faces_by_face_id_status_response_default import (
    PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault,
)
from .put_face_recognition_persons_by_person_id_response_default import (
    PutFaceRecognitionPersonsByPersonIdResponseDefault,
)
from .reindex_all_embeddings_schema import ReindexAllEmbeddingsSchema
from .reindex_embedding_schema import ReindexEmbeddingSchema
from .reindex_person_schema import ReindexPersonSchema
from .reindex_queue_record_schema import ReindexQueueRecordSchema
from .review_decision_base_schema import ReviewDecisionBaseSchema
from .same_person_decision_schema import SamePersonDecisionSchema
from .search_bulk_face_extract_schema import SearchBulkFaceExtractSchema
from .search_bulk_face_extract_schema_search_criteria import (
    SearchBulkFaceExtractSchemaSearchCriteria,
)
from .search_bulk_metadata_filling_schema import SearchBulkMetadataFillingSchema
from .search_bulk_metadata_filling_schema_search_criteria import (
    SearchBulkMetadataFillingSchemaSearchCriteria,
)
from .split_decision_result_schema import SplitDecisionResultSchema
from .split_decision_result_schema_face_moves_type_0_item import (
    SplitDecisionResultSchemaFaceMovesType0Item,
)
from .split_decision_result_schema_instance_moves_type_0_item import (
    SplitDecisionResultSchemaInstanceMovesType0Item,
)
from .split_decision_schema import SplitDecisionSchema
from .update_confirm_person_schema import UpdateConfirmPersonSchema
from .update_person_schema import UpdatePersonSchema
from .url_schema import URLSchema
from .versions_schema import VersionsSchema

__all__ = (
    "AssetVersionSchema",
    "BaseQueryParamsSchema",
    "BulkActionSchema",
    "BulkActionSchemaObjectType",
    "BulkConfirmPersonSchema",
    "BulkDeletePersonsByIdsSchema",
    "BulkDeletePersonsByVersionsSchema",
    "BulkDeletePersonsSchema",
    "BulkFaceExtractSchema",
    "BulkFaceExtractSchemaObjectType",
    "BulkFaceStatusUpdateResultSchema",
    "BulkFaceStatusUpdateSchema",
    "BulkFaceStatusUpdateSchemaStatus",
    "BulkMetadataFillingSchema",
    "BulkMetadataFillingSchemaObjectType",
    "BulkPersonByAssetAndVersion",
    "BulkPersonByAssetAndVersionListSchema",
    "BulkPersonByAssetAndVersionSchema",
    "BulkReindexPersonsSchema",
    "ChangePersonInstanceSchema",
    "CheckPersonsStatusSchema",
    "CleanupFinding",
    "CleanupFindingDecisionType0",
    "CleanupFindingEvidenceType0",
    "CleanupFindingListSchema",
    "CleanupFindingRefSchema",
    "CleanupFindingRefSchemaKind",
    "CleanupFindingSchema",
    "CleanupFindingSchemaDecisionType0",
    "CleanupFindingSchemaEvidenceType0",
    "CleanupFindingsQueryParamsSchema",
    "CleanupFindingsQueryParamsSchemaKind",
    "CleanupRun",
    "CleanupRunCountsType0",
    "CleanupRunListSchema",
    "CleanupRunMetricsType0",
    "CleanupRunSchema",
    "CleanupRunSchemaCountsType0",
    "CleanupRunSchemaMetricsType0",
    "CopyPersonsSchema",
    "CreatePersonSchema",
    "DeleteFaceRecognitionAssetsByAssetIdPersonsBulkResponseDefault",
    "DeleteFaceRecognitionPersonsBulkDeleteResponseDefault",
    "DeleteFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdResponseDefault",
    "DeleteFaceRecognitionPersonsByPersonIdBulkResponseDefault",
    "DeleteFaceRecognitionPersonsByPersonIdResponseDefault",
    "DeletePerson",
    "DeletePersonByVersion",
    "DeletePersonByVersionSchema",
    "DeletePersonSchema",
    "DifferentPeopleDecisionSchema",
    "EmbeddingBaseSchema",
    "EmbeddingBaseSchemaType",
    "EmbeddingByFaceSchema",
    "EmbeddingByFaceSchemaType",
    "EmbeddingByPersonSchema",
    "EmbeddingByPersonSchemaType",
    "EmbeddingByStatusSchema",
    "EmbeddingByStatusSchemaStatus",
    "EmbeddingByStatusSchemaType",
    "EmbeddingSchema",
    "EmbeddingSchemaStatus",
    "EmbeddingSchemaType",
    "Face",
    "FaceBaseSchema",
    "FaceBaseSchemaStatus",
    "FaceByAssetAndVersionSchema",
    "FaceByAssetAndVersionSchemaStatus",
    "FaceByPersonSchema",
    "FaceByPersonSchemaStatus",
    "FaceDecisionSchema",
    "FaceDecisionSchemaDecision",
    "FaceLandmarkSchema",
    "FaceListSchema",
    "FaceQualityComponentsType0",
    "FaceSchema",
    "FaceSchemaQualityComponentsType0",
    "FaceSchemaStatus",
    "FaceStatus",
    "FaceStatusUpdateSchema",
    "FaceStatusUpdateSchemaStatus",
    "GetFaceRecognitionAssetsByAssetIdVersionsByVersionIdPersonsResponseDefault",
    "GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault",
    "GetFaceRecognitionCleanupRunsByRunIdResponseDefault",
    "GetFaceRecognitionCleanupRunsResponseDefault",
    "GetFaceRecognitionPersonsByPersonIdCleanupDecisionsResponseDefault",
    "GetFaceRecognitionPersonsByPersonIdCleanupFindingsResponseDefault",
    "GetFaceRecognitionPersonsByPersonIdFacesByFaceIdImageUrlResponseDefault",
    "GetFaceRecognitionPersonsByPersonIdResponseDefault",
    "GetFaceRecognitionPersonsByPersonIdVersionsResponseDefault",
    "GetFaceRecognitionPersonsResponseDefault",
    "GetMetadataFillingAssetsByAssetIdVersionsByVersionIdStateResponseDefault",
    "GetMetadataFillingPlaygroundRunsByRunIdResponseDefault",
    "GetMetadataFillingProposalsAssetsByAssetIdVersionsByVersionIdResponseDefault",
    "GetMetadataFillingProposalsByJobIdResponseDefault",
    "JobsPrioritySchema",
    "JobsStateSchema",
    "JobsStateSchemaAction",
    "KeepTogetherDecisionSchema",
    "ListObjectsSchema",
    "LLMMetadataJobSchema",
    "MergeDecisionResultSchema",
    "MetadataFillingPlaygroundRunSchema",
    "MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0",
    "MetadataFillingPlaygroundRunSchemaStatus",
    "MetadataFillingPlaygroundRunSchemaUnknownReasonsType0",
    "MetadataFillingPlaygroundSchema",
    "MetadataFillingPlaygroundSchemaPromptOverridesType0",
    "MetadataFillingProposalByAssetQueryParamsSchema",
    "MetadataFillingProposalSchema",
    "MetadataFillingProposalSchemaReviewStatus",
    "MetadataFillingProposalSchemaUnknownReasonsType0",
    "MetadataFillingResponseSchema",
    "MetadataFillingResponseSchemaMetadataValuesType0",
    "MetadataFillingSchema",
    "MLDetectionQueueRecordSchema",
    "PatchFaceRecognitionPersonsByPersonIdResponseDefault",
    "Person",
    "PersonAssetsVersionsListSchema",
    "PersonByAssetAndVersion",
    "PersonByAssetAndVersionInAdmin",
    "PersonByAssetAndVersionInAdminSchema",
    "PersonByAssetAndVersionInAdminSchemaStatus",
    "PersonByAssetAndVersionInAdminStatus",
    "PersonByAssetAndVersionListSchema",
    "PersonByAssetAndVersionSchema",
    "PersonByAssetAndVersionSchemaStatus",
    "PersonByAssetAndVersionStatus",
    "PersonInstancesQueryParamsSchema",
    "PersonListSchema",
    "PersonListSchemaFacetsType0",
    "PersonReviewDecision",
    "PersonReviewDecisionListSchema",
    "PersonReviewDecisionSchema",
    "PersonSchema",
    "PersonSchemaStatus",
    "PersonsQueryParamsSchema",
    "PersonStatus",
    "PostFaceRecognitionBulkExtractResponseDefault",
    "PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault",
    "PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault",
    "PostFaceRecognitionEmbeddingsReindexResponseDefault",
    "PostFaceRecognitionExtractAssetsByAssetIdVersionsByVersionIdResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdChangePersonResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdAssetsByAssetIdVersionsByVersionIdConfirmPersonResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdCleanupDecisionsDifferentPeopleResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdCleanupDecisionsFacesResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdCleanupDecisionsSamePersonResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdCleanupDecisionsSplitResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdConfirmPersonResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdMergeByNewPersonIdResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdReindexResponseDefault",
    "PostFaceRecognitionPersonsByPersonIdUpdateAndConfirmResponseDefault",
    "PostFaceRecognitionPersonsReindexResponseDefault",
    "PostMetadataFillingAssetsByAssetIdVersionsByVersionIdResponseDefault",
    "PostMetadataFillingBulkResponseDefault",
    "PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault",
    "PostMetadataFillingProposalsByJobIdAcceptResponseDefault",
    "PostMetadataFillingProposalsByJobIdDiscardResponseDefault",
    "PostMetadataFillingProposalsByJobIdRegenerateResponseDefault",
    "PostMetadataFillingProposalsByParentJobIdBulkAcceptResponseDefault",
    "PostMetadataFillingProposalsByParentJobIdBulkDiscardResponseDefault",
    "PostSearchCriteriaFaceRecognitionBulkExtractResponseDefault",
    "PostSearchCriteriaMetadataFillingBulkResponseDefault",
    "PutFaceRecognitionChangePersonJobsStateResponseDefault",
    "PutFaceRecognitionJobsPriorityResponseDefault",
    "PutFaceRecognitionJobsStateResponseDefault",
    "PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault",
    "PutFaceRecognitionPersonsByPersonIdResponseDefault",
    "ReindexAllEmbeddingsSchema",
    "ReindexEmbeddingSchema",
    "ReindexPersonSchema",
    "ReindexQueueRecordSchema",
    "ReviewDecisionBaseSchema",
    "SamePersonDecisionSchema",
    "SearchBulkFaceExtractSchema",
    "SearchBulkFaceExtractSchemaSearchCriteria",
    "SearchBulkMetadataFillingSchema",
    "SearchBulkMetadataFillingSchemaSearchCriteria",
    "SplitDecisionResultSchema",
    "SplitDecisionResultSchemaFaceMovesType0Item",
    "SplitDecisionResultSchemaInstanceMovesType0Item",
    "SplitDecisionSchema",
    "UpdateConfirmPersonSchema",
    "UpdatePersonSchema",
    "URLSchema",
    "VersionsSchema",
)
