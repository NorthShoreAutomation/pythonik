"""Contains all the data models used in inputs/outputs"""

from .abort_storage_transcode_jobs_schema import AbortStorageTranscodeJobsSchema
from .analyze_schema import AnalyzeSchema
from .analyze_schema_force_type import AnalyzeSchemaForceType
from .asset_link_data import AssetLinkData
from .asset_link_url_schema import AssetLinkURLSchema
from .bulk_action_schema import BulkActionSchema
from .bulk_action_schema_object_type import BulkActionSchemaObjectType
from .bulk_analyze_schema import BulkAnalyzeSchema
from .bulk_analyze_schema_force_type import BulkAnalyzeSchemaForceType
from .bulk_analyze_schema_object_type import BulkAnalyzeSchemaObjectType
from .bulk_transcribe_schema import BulkTranscribeSchema
from .bulk_transcribe_schema_object_type import BulkTranscribeSchemaObjectType
from .delete_edge_transcode_workers_by_worker_id_response_default import (
    DeleteEdgeTranscodeWorkersByWorkerIdResponseDefault,
)
from .delete_storages_by_storage_id_files_by_file_id_transcode_response_default import (
    DeleteStoragesByStorageIdFilesByFileIdTranscodeResponseDefault,
)
from .delete_storages_by_storage_id_response_default import (
    DeleteStoragesByStorageIdResponseDefault,
)
from .delete_storages_by_storage_id_transcode_by_record_id_response_default import (
    DeleteStoragesByStorageIdTranscodeByRecordIdResponseDefault,
)
from .delete_transcode_by_transcode_job_id_response_default import (
    DeleteTranscodeByTranscodeJobIdResponseDefault,
)
from .edge_thumbnail_job_field_schema import EdgeThumbnailJobFieldSchema
from .edge_transcode_endpoint_schema import EdgeTranscodeEndpointSchema
from .edge_transcode_endpoint_schema_data_type_0 import (
    EdgeTranscodeEndpointSchemaDataType0,
)
from .edge_transcode_input_schema import EdgeTranscodeInputSchema
from .edge_transcode_job_field_schema import EdgeTranscodeJobFieldSchema
from .edge_transcode_job_schema import EdgeTranscodeJobSchema
from .edge_transcode_jobs_schema import EdgeTranscodeJobsSchema
from .edge_transcode_worker_schema import EdgeTranscodeWorkerSchema
from .edge_transcode_worker_schema_status import EdgeTranscodeWorkerSchemaStatus
from .edge_transcode_workers_schema import EdgeTranscodeWorkersSchema
from .edit_proxy_output import EditProxyOutput
from .edit_proxy_output_delivery_format import EditProxyOutputDeliveryFormat
from .edit_proxy_output_type import EditProxyOutputType
from .edit_proxy_profile import EditProxyProfile
from .edit_proxy_profile_type import EditProxyProfileType
from .edit_proxy_settings import EditProxySettings
from .edit_proxy_settings_encode import EditProxySettingsEncode
from .edit_proxy_settings_stereo_mapping import EditProxySettingsStereoMapping
from .edit_proxy_settings_type import EditProxySettingsType
from .endpoint_schema import EndpointSchema
from .endpoint_schema_data_type_0 import EndpointSchemaDataType0
from .endpoint_schema_headers_type_0 import EndpointSchemaHeadersType0
from .facet_bucket_schema import FacetBucketSchema
from .facet_schema import FacetSchema
from .file_input import FileInput
from .file_input_type import FileInputType
from .file_output import FileOutput
from .file_output_type import FileOutputType
from .file_receiving_output import FileReceivingOutput
from .file_set_input import FileSetInput
from .file_set_input_type import FileSetInputType
from .generate_collection_keyframe_schema import GenerateCollectionKeyframeSchema
from .get_edge_transcode_workers_by_worker_id_response_default import (
    GetEdgeTranscodeWorkersByWorkerIdResponseDefault,
)
from .get_edge_transcode_workers_response_default import (
    GetEdgeTranscodeWorkersResponseDefault,
)
from .get_storages_by_storage_id_edge_transcode_jobs_response_default import (
    GetStoragesByStorageIdEdgeTranscodeJobsResponseDefault,
)
from .get_storages_by_storage_id_transcode_by_record_id_response_default import (
    GetStoragesByStorageIdTranscodeByRecordIdResponseDefault,
)
from .get_storages_by_storage_id_transcode_response_default import (
    GetStoragesByStorageIdTranscodeResponseDefault,
)
from .get_transcode_by_object_type_by_object_id_response_default import (
    GetTranscodeByObjectTypeByObjectIdResponseDefault,
)
from .get_transcode_by_object_type_by_object_id_versions_by_version_id_response_default import (
    GetTranscodeByObjectTypeByObjectIdVersionsByVersionIdResponseDefault,
)
from .get_transcode_by_transcode_job_id_response_default import (
    GetTranscodeByTranscodeJobIdResponseDefault,
)
from .get_transcode_queue_response_default import GetTranscodeQueueResponseDefault
from .get_transcode_queue_system_response_default import (
    GetTranscodeQueueSystemResponseDefault,
)
from .image_output import ImageOutput
from .image_output_delivery_format import ImageOutputDeliveryFormat
from .image_output_type import ImageOutputType
from .inline_settings import InlineSettings
from .inline_settings_type import InlineSettingsType
from .input_ import Input
from .input_schema import InputSchema
from .job_base_schema import JobBaseSchema
from .job_schema import JobSchema
from .job_schema_analysis_data_type_0 import JobSchemaAnalysisDataType0
from .job_step import JobStep
from .job_step_schema import JobStepSchema
from .jobs_priority_schema import JobsPrioritySchema
from .jobs_state_schema import JobsStateSchema
from .jobs_state_schema_action import JobsStateSchemaAction
from .keyframe_image_output import KeyframeImageOutput
from .keyframe_image_output_delivery_format import KeyframeImageOutputDeliveryFormat
from .keyframe_image_output_type import KeyframeImageOutputType
from .keyframe_image_settings import KeyframeImageSettings
from .keyframe_image_settings_type import KeyframeImageSettingsType
from .keyframe_profile import KeyframeProfile
from .keyframe_profile_type import KeyframeProfileType
from .keyframe_settings import KeyframeSettings
from .keyframe_settings_type import KeyframeSettingsType
from .list_objects_schema import ListObjectsSchema
from .local_storage_file_transcode_job_schema import LocalStorageFileTranscodeJobSchema
from .local_storage_file_transcode_jobs_schema import (
    LocalStorageFileTranscodeJobsSchema,
)
from .local_transcode_input_schema import LocalTranscodeInputSchema
from .local_transcode_job_schema import LocalTranscodeJobSchema
from .local_transcode_job_schema_analysis_data_type_0 import (
    LocalTranscodeJobSchemaAnalysisDataType0,
)
from .media_info_profile import MediaInfoProfile
from .media_info_profile_type import MediaInfoProfileType
from .media_output import MediaOutput
from .media_output_delivery_format import MediaOutputDeliveryFormat
from .media_output_type import MediaOutputType
from .media_profile import MediaProfile
from .media_profile_type import MediaProfileType
from .media_settings import MediaSettings
from .media_settings_encode import MediaSettingsEncode
from .media_settings_stereo_mapping import MediaSettingsStereoMapping
from .media_settings_type import MediaSettingsType
from .media_understanding_profile import MediaUnderstandingProfile
from .media_understanding_profile_analyses_type_0_item import (
    MediaUnderstandingProfileAnalysesType0Item,
)
from .media_understanding_profile_type import MediaUnderstandingProfileType
from .output import Output
from .output_artifact import OutputArtifact
from .output_artifact_type import OutputArtifactType
from .output_endpoint import OutputEndpoint
from .output_endpoint_headers_type_0 import OutputEndpointHeadersType0
from .output_endpoint_schema import OutputEndpointSchema
from .output_endpoint_schema_headers_type_0 import OutputEndpointSchemaHeadersType0
from .patch_edge_transcode_workers_by_worker_id_response_default import (
    PatchEdgeTranscodeWorkersByWorkerIdResponseDefault,
)
from .post_analyze_assets_by_asset_id_profiles_by_profile_id_response_default import (
    PostAnalyzeAssetsByAssetIdProfilesByProfileIdResponseDefault,
)
from .post_analyze_assets_by_asset_id_profiles_default_by_media_type_response_default import (
    PostAnalyzeAssetsByAssetIdProfilesDefaultByMediaTypeResponseDefault,
)
from .post_analyze_assets_by_asset_id_profiles_default_response_default import (
    PostAnalyzeAssetsByAssetIdProfilesDefaultResponseDefault,
)
from .post_analyze_assets_by_asset_id_response_default import (
    PostAnalyzeAssetsByAssetIdResponseDefault,
)
from .post_analyze_bulk_response_default import PostAnalyzeBulkResponseDefault
from .post_edge_transcode_jobs_by_job_id_acknowledge_response_default import (
    PostEdgeTranscodeJobsByJobIdAcknowledgeResponseDefault,
)
from .post_edge_transcode_workers_response_default import (
    PostEdgeTranscodeWorkersResponseDefault,
)
from .post_keyframes_collections_by_collection_id_response_default import (
    PostKeyframesCollectionsByCollectionIdResponseDefault,
)
from .post_keyframes_playlists_by_playlist_id_response_default import (
    PostKeyframesPlaylistsByPlaylistIdResponseDefault,
)
from .post_search_criteria_analyze_bulk_response_default import (
    PostSearchCriteriaAnalyzeBulkResponseDefault,
)
from .post_search_criteria_transcribe_bulk_response_default import (
    PostSearchCriteriaTranscribeBulkResponseDefault,
)
from .post_transcode_1_response_default import PostTranscode1ResponseDefault
from .post_transcode_by_transcode_job_id_position_by_position_response_default import (
    PostTranscodeByTranscodeJobIdPositionByPositionResponseDefault,
)
from .post_transcode_response_default import PostTranscodeResponseDefault
from .post_transcribe_assets_by_asset_id_profiles_default_response_default import (
    PostTranscribeAssetsByAssetIdProfilesDefaultResponseDefault,
)
from .post_transcribe_bulk_response_default import PostTranscribeBulkResponseDefault
from .profile import Profile
from .profile_attachment import ProfileAttachment
from .profile_attachment_type import ProfileAttachmentType
from .profile_group import ProfileGroup
from .proxy_input import ProxyInput
from .proxy_input_type import ProxyInputType
from .proxy_output import ProxyOutput
from .proxy_output_delivery_format import ProxyOutputDeliveryFormat
from .proxy_output_type import ProxyOutputType
from .put_edge_transcode_workers_by_worker_id_response_default import (
    PutEdgeTranscodeWorkersByWorkerIdResponseDefault,
)
from .put_transcode_by_transcode_job_id_priority_by_priority_response_default import (
    PutTranscodeByTranscodeJobIdPriorityByPriorityResponseDefault,
)
from .read_from_transcoder import ReadFromTranscoder
from .read_from_transcoder_type import ReadFromTranscoderType
from .reindex_queue_record_schema import ReindexQueueRecordSchema
from .search_bulk_analyze_schema import SearchBulkAnalyzeSchema
from .search_bulk_analyze_schema_force_type import SearchBulkAnalyzeSchemaForceType
from .search_bulk_analyze_schema_search_criteria import (
    SearchBulkAnalyzeSchemaSearchCriteria,
)
from .search_bulk_transcribe_schema import SearchBulkTranscribeSchema
from .search_bulk_transcribe_schema_search_criteria import (
    SearchBulkTranscribeSchemaSearchCriteria,
)
from .segment_receiving_output import SegmentReceivingOutput
from .segments_output import SegmentsOutput
from .segments_output_type import SegmentsOutputType
from .settings_source import SettingsSource
from .source_format_output import SourceFormatOutput
from .source_format_output_type import SourceFormatOutputType
from .specified_keyframes import SpecifiedKeyframes
from .specified_keyframes_schema import SpecifiedKeyframesSchema
from .stored_file_receiving_output import StoredFileReceivingOutput
from .subclip import Subclip
from .thumbnail_job import ThumbnailJob
from .thumbnail_job_schema import ThumbnailJobSchema
from .timeline_destination import TimelineDestination
from .timeline_destination_expositions_type_0_item import (
    TimelineDestinationExpositionsType0Item,
)
from .timeline_destination_on_existing import TimelineDestinationOnExisting
from .timeline_output import TimelineOutput
from .timeline_output_type import TimelineOutputType
from .transcode_elastic_queue_record import TranscodeElasticQueueRecord
from .transcode_elastic_queue_record_schema import TranscodeElasticQueueRecordSchema
from .transcode_es_queue_records_schema import TranscodeESQueueRecordsSchema
from .transcode_job import TranscodeJob
from .transcode_job_schema import TranscodeJobSchema
from .transcode_queue_object_schema import TranscodeQueueObjectSchema
from .transcode_queue_record_schema import TranscodeQueueRecordSchema
from .transcode_queue_schema import TranscodeQueueSchema
from .transcode_queue_schema_facets_type_0 import TranscodeQueueSchemaFacetsType0
from .transcode_request import TranscodeRequest
from .transcode_request_type import TranscodeRequestType
from .transcode_validate_media_info_schema import TranscodeValidateMediaInfoSchema
from .transcoders import Transcoders
from .transcoders_schema import TranscodersSchema
from .transcoders_schema_settings_type_0 import TranscodersSchemaSettingsType0
from .transcoders_settings_type_0 import TranscodersSettingsType0
from .transcribe_schema import TranscribeSchema
from .transcription_profile import TranscriptionProfile
from .transcription_profile_type import TranscriptionProfileType
from .v1_job_input_schema import V1JobInputSchema
from .v1_job_schema import V1JobSchema
from .v1_job_schema_analysis_data_type_0 import V1JobSchemaAnalysisDataType0
from .v1_job_thumbnail import V1JobThumbnail
from .v1_job_thumbnail_schema import V1JobThumbnailSchema
from .wildmoka_pipeline_transcode import WildmokaPipelineTranscode
from .wildmoka_pipeline_transcode_graph import WildmokaPipelineTranscodeGraph
from .wildmoka_pipeline_transcode_parameters import WildmokaPipelineTranscodeParameters
from .wildmoka_protect_transcode import WildmokaProtectTranscode
from .wildmoka_protect_transcode_callback_headers import (
    WildmokaProtectTranscodeCallbackHeaders,
)
from .wildmoka_protect_transcode_create_file_callback_payload import (
    WildmokaProtectTranscodeCreateFileCallbackPayload,
)

__all__ = (
    "AbortStorageTranscodeJobsSchema",
    "AnalyzeSchema",
    "AnalyzeSchemaForceType",
    "AssetLinkData",
    "AssetLinkURLSchema",
    "BulkActionSchema",
    "BulkActionSchemaObjectType",
    "BulkAnalyzeSchema",
    "BulkAnalyzeSchemaForceType",
    "BulkAnalyzeSchemaObjectType",
    "BulkTranscribeSchema",
    "BulkTranscribeSchemaObjectType",
    "DeleteEdgeTranscodeWorkersByWorkerIdResponseDefault",
    "DeleteStoragesByStorageIdFilesByFileIdTranscodeResponseDefault",
    "DeleteStoragesByStorageIdResponseDefault",
    "DeleteStoragesByStorageIdTranscodeByRecordIdResponseDefault",
    "DeleteTranscodeByTranscodeJobIdResponseDefault",
    "EdgeThumbnailJobFieldSchema",
    "EdgeTranscodeEndpointSchema",
    "EdgeTranscodeEndpointSchemaDataType0",
    "EdgeTranscodeInputSchema",
    "EdgeTranscodeJobFieldSchema",
    "EdgeTranscodeJobSchema",
    "EdgeTranscodeJobsSchema",
    "EdgeTranscodeWorkerSchema",
    "EdgeTranscodeWorkerSchemaStatus",
    "EdgeTranscodeWorkersSchema",
    "EditProxyOutput",
    "EditProxyOutputDeliveryFormat",
    "EditProxyOutputType",
    "EditProxyProfile",
    "EditProxyProfileType",
    "EditProxySettings",
    "EditProxySettingsEncode",
    "EditProxySettingsStereoMapping",
    "EditProxySettingsType",
    "EndpointSchema",
    "EndpointSchemaDataType0",
    "EndpointSchemaHeadersType0",
    "FacetBucketSchema",
    "FacetSchema",
    "FileInput",
    "FileInputType",
    "FileOutput",
    "FileOutputType",
    "FileReceivingOutput",
    "FileSetInput",
    "FileSetInputType",
    "GenerateCollectionKeyframeSchema",
    "GetEdgeTranscodeWorkersByWorkerIdResponseDefault",
    "GetEdgeTranscodeWorkersResponseDefault",
    "GetStoragesByStorageIdEdgeTranscodeJobsResponseDefault",
    "GetStoragesByStorageIdTranscodeByRecordIdResponseDefault",
    "GetStoragesByStorageIdTranscodeResponseDefault",
    "GetTranscodeByObjectTypeByObjectIdResponseDefault",
    "GetTranscodeByObjectTypeByObjectIdVersionsByVersionIdResponseDefault",
    "GetTranscodeByTranscodeJobIdResponseDefault",
    "GetTranscodeQueueResponseDefault",
    "GetTranscodeQueueSystemResponseDefault",
    "ImageOutput",
    "ImageOutputDeliveryFormat",
    "ImageOutputType",
    "InlineSettings",
    "InlineSettingsType",
    "Input",
    "InputSchema",
    "JobBaseSchema",
    "JobSchema",
    "JobSchemaAnalysisDataType0",
    "JobsPrioritySchema",
    "JobsStateSchema",
    "JobsStateSchemaAction",
    "JobStep",
    "JobStepSchema",
    "KeyframeImageOutput",
    "KeyframeImageOutputDeliveryFormat",
    "KeyframeImageOutputType",
    "KeyframeImageSettings",
    "KeyframeImageSettingsType",
    "KeyframeProfile",
    "KeyframeProfileType",
    "KeyframeSettings",
    "KeyframeSettingsType",
    "ListObjectsSchema",
    "LocalStorageFileTranscodeJobSchema",
    "LocalStorageFileTranscodeJobsSchema",
    "LocalTranscodeInputSchema",
    "LocalTranscodeJobSchema",
    "LocalTranscodeJobSchemaAnalysisDataType0",
    "MediaInfoProfile",
    "MediaInfoProfileType",
    "MediaOutput",
    "MediaOutputDeliveryFormat",
    "MediaOutputType",
    "MediaProfile",
    "MediaProfileType",
    "MediaSettings",
    "MediaSettingsEncode",
    "MediaSettingsStereoMapping",
    "MediaSettingsType",
    "MediaUnderstandingProfile",
    "MediaUnderstandingProfileAnalysesType0Item",
    "MediaUnderstandingProfileType",
    "Output",
    "OutputArtifact",
    "OutputArtifactType",
    "OutputEndpoint",
    "OutputEndpointHeadersType0",
    "OutputEndpointSchema",
    "OutputEndpointSchemaHeadersType0",
    "PatchEdgeTranscodeWorkersByWorkerIdResponseDefault",
    "PostAnalyzeAssetsByAssetIdProfilesByProfileIdResponseDefault",
    "PostAnalyzeAssetsByAssetIdProfilesDefaultByMediaTypeResponseDefault",
    "PostAnalyzeAssetsByAssetIdProfilesDefaultResponseDefault",
    "PostAnalyzeAssetsByAssetIdResponseDefault",
    "PostAnalyzeBulkResponseDefault",
    "PostEdgeTranscodeJobsByJobIdAcknowledgeResponseDefault",
    "PostEdgeTranscodeWorkersResponseDefault",
    "PostKeyframesCollectionsByCollectionIdResponseDefault",
    "PostKeyframesPlaylistsByPlaylistIdResponseDefault",
    "PostSearchCriteriaAnalyzeBulkResponseDefault",
    "PostSearchCriteriaTranscribeBulkResponseDefault",
    "PostTranscode1ResponseDefault",
    "PostTranscodeByTranscodeJobIdPositionByPositionResponseDefault",
    "PostTranscodeResponseDefault",
    "PostTranscribeAssetsByAssetIdProfilesDefaultResponseDefault",
    "PostTranscribeBulkResponseDefault",
    "Profile",
    "ProfileAttachment",
    "ProfileAttachmentType",
    "ProfileGroup",
    "ProxyInput",
    "ProxyInputType",
    "ProxyOutput",
    "ProxyOutputDeliveryFormat",
    "ProxyOutputType",
    "PutEdgeTranscodeWorkersByWorkerIdResponseDefault",
    "PutTranscodeByTranscodeJobIdPriorityByPriorityResponseDefault",
    "ReadFromTranscoder",
    "ReadFromTranscoderType",
    "ReindexQueueRecordSchema",
    "SearchBulkAnalyzeSchema",
    "SearchBulkAnalyzeSchemaForceType",
    "SearchBulkAnalyzeSchemaSearchCriteria",
    "SearchBulkTranscribeSchema",
    "SearchBulkTranscribeSchemaSearchCriteria",
    "SegmentReceivingOutput",
    "SegmentsOutput",
    "SegmentsOutputType",
    "SettingsSource",
    "SourceFormatOutput",
    "SourceFormatOutputType",
    "SpecifiedKeyframes",
    "SpecifiedKeyframesSchema",
    "StoredFileReceivingOutput",
    "Subclip",
    "ThumbnailJob",
    "ThumbnailJobSchema",
    "TimelineDestination",
    "TimelineDestinationExpositionsType0Item",
    "TimelineDestinationOnExisting",
    "TimelineOutput",
    "TimelineOutputType",
    "TranscodeElasticQueueRecord",
    "TranscodeElasticQueueRecordSchema",
    "TranscodeESQueueRecordsSchema",
    "TranscodeJob",
    "TranscodeJobSchema",
    "TranscodeQueueObjectSchema",
    "TranscodeQueueRecordSchema",
    "TranscodeQueueSchema",
    "TranscodeQueueSchemaFacetsType0",
    "TranscodeRequest",
    "TranscodeRequestType",
    "Transcoders",
    "TranscodersSchema",
    "TranscodersSchemaSettingsType0",
    "TranscodersSettingsType0",
    "TranscodeValidateMediaInfoSchema",
    "TranscribeSchema",
    "TranscriptionProfile",
    "TranscriptionProfileType",
    "V1JobInputSchema",
    "V1JobSchema",
    "V1JobSchemaAnalysisDataType0",
    "V1JobThumbnail",
    "V1JobThumbnailSchema",
    "WildmokaPipelineTranscode",
    "WildmokaPipelineTranscodeGraph",
    "WildmokaPipelineTranscodeParameters",
    "WildmokaProtectTranscode",
    "WildmokaProtectTranscodeCallbackHeaders",
    "WildmokaProtectTranscodeCreateFileCallbackPayload",
)
