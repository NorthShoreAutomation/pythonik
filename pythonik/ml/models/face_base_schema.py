from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.face_base_schema_status import FaceBaseSchemaStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="FaceBaseSchema")


@_attrs_define
class FaceBaseSchema:
    """
    Attributes:
        augmented_embedding_ids (list[UUID] | None | Unset):
        created_by_user (None | Unset | UUID):
        date_created (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        directory_path (None | str | Unset):
        embedding_id (None | Unset | UUID):
        filename (None | str | Unset):
        image_url (None | str | Unset):
        low_confidence_reason (None | str | Unset):
        quality_flags (list[str] | None | Unset):
        quality_score (float | None | Unset):
        status (FaceBaseSchemaStatus | None | Unset):
        status_changed_at (datetime.datetime | None | Unset):
        status_source (None | str | Unset):
        storage_id (None | Unset | UUID):
    """

    augmented_embedding_ids: list[UUID] | None | Unset = UNSET
    created_by_user: None | Unset | UUID = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    directory_path: None | str | Unset = UNSET
    embedding_id: None | Unset | UUID = UNSET
    filename: None | str | Unset = UNSET
    image_url: None | str | Unset = UNSET
    low_confidence_reason: None | str | Unset = UNSET
    quality_flags: list[str] | None | Unset = UNSET
    quality_score: float | None | Unset = UNSET
    status: FaceBaseSchemaStatus | None | Unset = UNSET
    status_changed_at: datetime.datetime | None | Unset = UNSET
    status_source: None | str | Unset = UNSET
    storage_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        low_confidence_reason: None | str | Unset
        if isinstance(self.low_confidence_reason, Unset):
            low_confidence_reason = UNSET
        else:
            low_confidence_reason = self.low_confidence_reason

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, FaceBaseSchemaStatus):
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if augmented_embedding_ids is not UNSET:
            field_dict["augmented_embedding_ids"] = augmented_embedding_ids
        if created_by_user is not UNSET:
            field_dict["created_by_user"] = created_by_user
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if directory_path is not UNSET:
            field_dict["directory_path"] = directory_path
        if embedding_id is not UNSET:
            field_dict["embedding_id"] = embedding_id
        if filename is not UNSET:
            field_dict["filename"] = filename
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if low_confidence_reason is not UNSET:
            field_dict["low_confidence_reason"] = low_confidence_reason
        if quality_flags is not UNSET:
            field_dict["quality_flags"] = quality_flags
        if quality_score is not UNSET:
            field_dict["quality_score"] = quality_score
        if status is not UNSET:
            field_dict["status"] = status
        if status_changed_at is not UNSET:
            field_dict["status_changed_at"] = status_changed_at
        if status_source is not UNSET:
            field_dict["status_source"] = status_source
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("image_url", UNSET))

        def _parse_low_confidence_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        low_confidence_reason = _parse_low_confidence_reason(
            d.pop("low_confidence_reason", UNSET)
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

        def _parse_status(data: object) -> FaceBaseSchemaStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = FaceBaseSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FaceBaseSchemaStatus | None | Unset, data)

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

        face_base_schema = cls(
            augmented_embedding_ids=augmented_embedding_ids,
            created_by_user=created_by_user,
            date_created=date_created,
            date_modified=date_modified,
            directory_path=directory_path,
            embedding_id=embedding_id,
            filename=filename,
            image_url=image_url,
            low_confidence_reason=low_confidence_reason,
            quality_flags=quality_flags,
            quality_score=quality_score,
            status=status,
            status_changed_at=status_changed_at,
            status_source=status_source,
            storage_id=storage_id,
        )

        face_base_schema.additional_properties = d
        return face_base_schema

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
