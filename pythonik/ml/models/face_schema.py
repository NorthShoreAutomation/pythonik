from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.face_schema_status import FaceSchemaStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.face_landmark_schema import FaceLandmarkSchema
    from ..models.face_schema_quality_components_type_0 import (
        FaceSchemaQualityComponentsType0,
    )


T = TypeVar("T", bound="FaceSchema")


@_attrs_define
class FaceSchema:
    """
    Attributes:
        asset_id (None | Unset | UUID):
        augmented_embedding_ids (list[UUID] | None | Unset):
        bounding_box (list[float] | None | Unset):
        created_by_user (None | Unset | UUID):
        date_created (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        detection_probability (float | None | Unset):
        directory_path (None | str | Unset):
        embedding_id (None | Unset | UUID):
        filename (None | str | Unset):
        id (None | Unset | UUID):
        image_url (None | str | Unset):
        landmarks (list[FaceLandmarkSchema] | None | Unset):
        low_confidence_reason (None | str | Unset):
        match_distance (float | None | Unset):
        person_id (None | Unset | UUID):
        quality_components (FaceSchemaQualityComponentsType0 | None | Unset):
        quality_flags (list[str] | None | Unset):
        quality_score (float | None | Unset):
        src_image_height (int | None | Unset):
        src_image_width (int | None | Unset):
        status (FaceSchemaStatus | None | Unset):
        status_changed_at (datetime.datetime | None | Unset):
        status_source (None | str | Unset):
        storage_id (None | Unset | UUID):
        system_domain_id (None | Unset | UUID):
        timestamp_ms (int | None | Unset):
        version_id (None | Unset | UUID):
    """

    asset_id: None | Unset | UUID = UNSET
    augmented_embedding_ids: list[UUID] | None | Unset = UNSET
    bounding_box: list[float] | None | Unset = UNSET
    created_by_user: None | Unset | UUID = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    detection_probability: float | None | Unset = UNSET
    directory_path: None | str | Unset = UNSET
    embedding_id: None | Unset | UUID = UNSET
    filename: None | str | Unset = UNSET
    id: None | Unset | UUID = UNSET
    image_url: None | str | Unset = UNSET
    landmarks: list[FaceLandmarkSchema] | None | Unset = UNSET
    low_confidence_reason: None | str | Unset = UNSET
    match_distance: float | None | Unset = UNSET
    person_id: None | Unset | UUID = UNSET
    quality_components: FaceSchemaQualityComponentsType0 | None | Unset = UNSET
    quality_flags: list[str] | None | Unset = UNSET
    quality_score: float | None | Unset = UNSET
    src_image_height: int | None | Unset = UNSET
    src_image_width: int | None | Unset = UNSET
    status: FaceSchemaStatus | None | Unset = UNSET
    status_changed_at: datetime.datetime | None | Unset = UNSET
    status_source: None | str | Unset = UNSET
    storage_id: None | Unset | UUID = UNSET
    system_domain_id: None | Unset | UUID = UNSET
    timestamp_ms: int | None | Unset = UNSET
    version_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.face_schema_quality_components_type_0 import (
            FaceSchemaQualityComponentsType0,
        )

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        elif isinstance(self.asset_id, UUID):
            asset_id = str(self.asset_id)
        else:
            asset_id = self.asset_id

        augmented_embedding_ids: list[str] | None | Unset
        if isinstance(self.augmented_embedding_ids, Unset):
            augmented_embedding_ids = UNSET
        elif isinstance(self.augmented_embedding_ids, list):
            augmented_embedding_ids = []
            for (
                augmented_embedding_ids_type_0_item_data
            ) in self.augmented_embedding_ids:
                augmented_embedding_ids_type_0_item = str(
                    augmented_embedding_ids_type_0_item_data
                )
                augmented_embedding_ids.append(augmented_embedding_ids_type_0_item)

        else:
            augmented_embedding_ids = self.augmented_embedding_ids

        bounding_box: list[float] | None | Unset
        if isinstance(self.bounding_box, Unset):
            bounding_box = UNSET
        elif isinstance(self.bounding_box, list):
            bounding_box = self.bounding_box

        else:
            bounding_box = self.bounding_box

        created_by_user: None | str | Unset
        if isinstance(self.created_by_user, Unset):
            created_by_user = UNSET
        elif isinstance(self.created_by_user, UUID):
            created_by_user = str(self.created_by_user)
        else:
            created_by_user = self.created_by_user

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        date_modified: None | str | Unset
        if isinstance(self.date_modified, Unset):
            date_modified = UNSET
        elif isinstance(self.date_modified, datetime.datetime):
            date_modified = self.date_modified.isoformat()
        else:
            date_modified = self.date_modified

        detection_probability: float | None | Unset
        if isinstance(self.detection_probability, Unset):
            detection_probability = UNSET
        else:
            detection_probability = self.detection_probability

        directory_path: None | str | Unset
        if isinstance(self.directory_path, Unset):
            directory_path = UNSET
        else:
            directory_path = self.directory_path

        embedding_id: None | str | Unset
        if isinstance(self.embedding_id, Unset):
            embedding_id = UNSET
        elif isinstance(self.embedding_id, UUID):
            embedding_id = str(self.embedding_id)
        else:
            embedding_id = self.embedding_id

        filename: None | str | Unset
        if isinstance(self.filename, Unset):
            filename = UNSET
        else:
            filename = self.filename

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        landmarks: list[dict[str, Any]] | None | Unset
        if isinstance(self.landmarks, Unset):
            landmarks = UNSET
        elif isinstance(self.landmarks, list):
            landmarks = []
            for landmarks_type_0_item_data in self.landmarks:
                landmarks_type_0_item = landmarks_type_0_item_data.to_dict()
                landmarks.append(landmarks_type_0_item)

        else:
            landmarks = self.landmarks

        low_confidence_reason: None | str | Unset
        if isinstance(self.low_confidence_reason, Unset):
            low_confidence_reason = UNSET
        else:
            low_confidence_reason = self.low_confidence_reason

        match_distance: float | None | Unset
        if isinstance(self.match_distance, Unset):
            match_distance = UNSET
        else:
            match_distance = self.match_distance

        person_id: None | str | Unset
        if isinstance(self.person_id, Unset):
            person_id = UNSET
        elif isinstance(self.person_id, UUID):
            person_id = str(self.person_id)
        else:
            person_id = self.person_id

        quality_components: dict[str, Any] | None | Unset
        if isinstance(self.quality_components, Unset):
            quality_components = UNSET
        elif isinstance(self.quality_components, FaceSchemaQualityComponentsType0):
            quality_components = self.quality_components.to_dict()
        else:
            quality_components = self.quality_components

        quality_flags: list[str] | None | Unset
        if isinstance(self.quality_flags, Unset):
            quality_flags = UNSET
        elif isinstance(self.quality_flags, list):
            quality_flags = self.quality_flags

        else:
            quality_flags = self.quality_flags

        quality_score: float | None | Unset
        if isinstance(self.quality_score, Unset):
            quality_score = UNSET
        else:
            quality_score = self.quality_score

        src_image_height: int | None | Unset
        if isinstance(self.src_image_height, Unset):
            src_image_height = UNSET
        else:
            src_image_height = self.src_image_height

        src_image_width: int | None | Unset
        if isinstance(self.src_image_width, Unset):
            src_image_width = UNSET
        else:
            src_image_width = self.src_image_width

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, FaceSchemaStatus):
            status = self.status.value
        else:
            status = self.status

        status_changed_at: None | str | Unset
        if isinstance(self.status_changed_at, Unset):
            status_changed_at = UNSET
        elif isinstance(self.status_changed_at, datetime.datetime):
            status_changed_at = self.status_changed_at.isoformat()
        else:
            status_changed_at = self.status_changed_at

        status_source: None | str | Unset
        if isinstance(self.status_source, Unset):
            status_source = UNSET
        else:
            status_source = self.status_source

        storage_id: None | str | Unset
        if isinstance(self.storage_id, Unset):
            storage_id = UNSET
        elif isinstance(self.storage_id, UUID):
            storage_id = str(self.storage_id)
        else:
            storage_id = self.storage_id

        system_domain_id: None | str | Unset
        if isinstance(self.system_domain_id, Unset):
            system_domain_id = UNSET
        elif isinstance(self.system_domain_id, UUID):
            system_domain_id = str(self.system_domain_id)
        else:
            system_domain_id = self.system_domain_id

        timestamp_ms: int | None | Unset
        if isinstance(self.timestamp_ms, Unset):
            timestamp_ms = UNSET
        else:
            timestamp_ms = self.timestamp_ms

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        elif isinstance(self.version_id, UUID):
            version_id = str(self.version_id)
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["asset_id"] = asset_id
        if augmented_embedding_ids is not UNSET:
            field_dict["augmented_embedding_ids"] = augmented_embedding_ids
        if bounding_box is not UNSET:
            field_dict["bounding_box"] = bounding_box
        if created_by_user is not UNSET:
            field_dict["created_by_user"] = created_by_user
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if detection_probability is not UNSET:
            field_dict["detection_probability"] = detection_probability
        if directory_path is not UNSET:
            field_dict["directory_path"] = directory_path
        if embedding_id is not UNSET:
            field_dict["embedding_id"] = embedding_id
        if filename is not UNSET:
            field_dict["filename"] = filename
        if id is not UNSET:
            field_dict["id"] = id
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if landmarks is not UNSET:
            field_dict["landmarks"] = landmarks
        if low_confidence_reason is not UNSET:
            field_dict["low_confidence_reason"] = low_confidence_reason
        if match_distance is not UNSET:
            field_dict["match_distance"] = match_distance
        if person_id is not UNSET:
            field_dict["person_id"] = person_id
        if quality_components is not UNSET:
            field_dict["quality_components"] = quality_components
        if quality_flags is not UNSET:
            field_dict["quality_flags"] = quality_flags
        if quality_score is not UNSET:
            field_dict["quality_score"] = quality_score
        if src_image_height is not UNSET:
            field_dict["src_image_height"] = src_image_height
        if src_image_width is not UNSET:
            field_dict["src_image_width"] = src_image_width
        if status is not UNSET:
            field_dict["status"] = status
        if status_changed_at is not UNSET:
            field_dict["status_changed_at"] = status_changed_at
        if status_source is not UNSET:
            field_dict["status_source"] = status_source
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id
        if system_domain_id is not UNSET:
            field_dict["system_domain_id"] = system_domain_id
        if timestamp_ms is not UNSET:
            field_dict["timestamp_ms"] = timestamp_ms
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.face_landmark_schema import FaceLandmarkSchema
        from ..models.face_schema_quality_components_type_0 import (
            FaceSchemaQualityComponentsType0,
        )

        d = dict(src_dict)

        def _parse_asset_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                asset_id_type_0 = UUID(data)

                return asset_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        asset_id = _parse_asset_id(d.pop("asset_id", UNSET))

        def _parse_augmented_embedding_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                augmented_embedding_ids_type_0 = []
                _augmented_embedding_ids_type_0 = data
                for (
                    augmented_embedding_ids_type_0_item_data
                ) in _augmented_embedding_ids_type_0:
                    augmented_embedding_ids_type_0_item = UUID(
                        augmented_embedding_ids_type_0_item_data
                    )

                    augmented_embedding_ids_type_0.append(
                        augmented_embedding_ids_type_0_item
                    )

                return augmented_embedding_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        augmented_embedding_ids = _parse_augmented_embedding_ids(
            d.pop("augmented_embedding_ids", UNSET)
        )

        def _parse_bounding_box(data: object) -> list[float] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bounding_box_type_0 = cast(list[float], data)

                return bounding_box_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None | Unset, data)

        bounding_box = _parse_bounding_box(d.pop("bounding_box", UNSET))

        def _parse_created_by_user(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_user_type_0 = UUID(data)

                return created_by_user_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by_user = _parse_created_by_user(d.pop("created_by_user", UNSET))

        def _parse_date_created(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_created_type_0 = datetime.datetime.fromisoformat(data)

                return date_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_created = _parse_date_created(d.pop("date_created", UNSET))

        def _parse_date_modified(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_modified_type_0 = datetime.datetime.fromisoformat(data)

                return date_modified_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_modified = _parse_date_modified(d.pop("date_modified", UNSET))

        def _parse_detection_probability(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        detection_probability = _parse_detection_probability(
            d.pop("detection_probability", UNSET)
        )

        def _parse_directory_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directory_path = _parse_directory_path(d.pop("directory_path", UNSET))

        def _parse_embedding_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                embedding_id_type_0 = UUID(data)

                return embedding_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        embedding_id = _parse_embedding_id(d.pop("embedding_id", UNSET))

        def _parse_filename(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filename = _parse_filename(d.pop("filename", UNSET))

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("image_url", UNSET))

        def _parse_landmarks(data: object) -> list[FaceLandmarkSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                landmarks_type_0 = []
                _landmarks_type_0 = data
                for landmarks_type_0_item_data in _landmarks_type_0:
                    landmarks_type_0_item = FaceLandmarkSchema.from_dict(
                        landmarks_type_0_item_data
                    )

                    landmarks_type_0.append(landmarks_type_0_item)

                return landmarks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FaceLandmarkSchema] | None | Unset, data)

        landmarks = _parse_landmarks(d.pop("landmarks", UNSET))

        def _parse_low_confidence_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        low_confidence_reason = _parse_low_confidence_reason(
            d.pop("low_confidence_reason", UNSET)
        )

        def _parse_match_distance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        match_distance = _parse_match_distance(d.pop("match_distance", UNSET))

        def _parse_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                person_id_type_0 = UUID(data)

                return person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        person_id = _parse_person_id(d.pop("person_id", UNSET))

        def _parse_quality_components(
            data: object,
        ) -> FaceSchemaQualityComponentsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quality_components_type_0 = FaceSchemaQualityComponentsType0.from_dict(
                    data
                )

                return quality_components_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FaceSchemaQualityComponentsType0 | None | Unset, data)

        quality_components = _parse_quality_components(
            d.pop("quality_components", UNSET)
        )

        def _parse_quality_flags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quality_flags_type_0 = cast(list[str], data)

                return quality_flags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        quality_flags = _parse_quality_flags(d.pop("quality_flags", UNSET))

        def _parse_quality_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quality_score = _parse_quality_score(d.pop("quality_score", UNSET))

        def _parse_src_image_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        src_image_height = _parse_src_image_height(d.pop("src_image_height", UNSET))

        def _parse_src_image_width(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        src_image_width = _parse_src_image_width(d.pop("src_image_width", UNSET))

        def _parse_status(data: object) -> FaceSchemaStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = FaceSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FaceSchemaStatus | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_status_changed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_changed_at_type_0 = datetime.datetime.fromisoformat(data)

                return status_changed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        status_changed_at = _parse_status_changed_at(d.pop("status_changed_at", UNSET))

        def _parse_status_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_source = _parse_status_source(d.pop("status_source", UNSET))

        def _parse_storage_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                storage_id_type_0 = UUID(data)

                return storage_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        storage_id = _parse_storage_id(d.pop("storage_id", UNSET))

        def _parse_system_domain_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                system_domain_id_type_0 = UUID(data)

                return system_domain_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        system_domain_id = _parse_system_domain_id(d.pop("system_domain_id", UNSET))

        def _parse_timestamp_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp_ms = _parse_timestamp_ms(d.pop("timestamp_ms", UNSET))

        def _parse_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                version_id_type_0 = UUID(data)

                return version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        version_id = _parse_version_id(d.pop("version_id", UNSET))

        face_schema = cls(
            asset_id=asset_id,
            augmented_embedding_ids=augmented_embedding_ids,
            bounding_box=bounding_box,
            created_by_user=created_by_user,
            date_created=date_created,
            date_modified=date_modified,
            detection_probability=detection_probability,
            directory_path=directory_path,
            embedding_id=embedding_id,
            filename=filename,
            id=id,
            image_url=image_url,
            landmarks=landmarks,
            low_confidence_reason=low_confidence_reason,
            match_distance=match_distance,
            person_id=person_id,
            quality_components=quality_components,
            quality_flags=quality_flags,
            quality_score=quality_score,
            src_image_height=src_image_height,
            src_image_width=src_image_width,
            status=status,
            status_changed_at=status_changed_at,
            status_source=status_source,
            storage_id=storage_id,
            system_domain_id=system_domain_id,
            timestamp_ms=timestamp_ms,
            version_id=version_id,
        )

        face_schema.additional_properties = d
        return face_schema

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
