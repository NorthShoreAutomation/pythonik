from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.restore_collection_to_storage_request_schema_restore_priority_type_1 import (
    RestoreCollectionToStorageRequestSchemaRestorePriorityType1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RestoreCollectionToStorageRequestSchema")


@_attrs_define
class RestoreCollectionToStorageRequestSchema:
    """
    Attributes:
        id (UUID): ID of the object to transfer.
        all_versions (bool | None | Unset):  Default: False.
        destination_directory_path (None | str | Unset):
        formats (list[str] | None | Unset): List of format names to transfer. If not specified, ORIGINAL will be
            transferred.
        keep_collection_structure (bool | None | Unset): Whether to keep the collection structure when transferring
            collections. Default: False.
        keep_parent_collection_structure (bool | None | Unset): Whether to keep the parent collection structure when
            transferring collections. Default: False.
        preferred_original_storage_id (None | Unset | UUID):
        restore_priority (None | RestoreCollectionToStorageRequestSchemaRestorePriorityType1 | Unset):
        version_ids (list[UUID] | None | Unset): List of version IDs to transfer.
    """

    id: UUID
    all_versions: bool | None | Unset = False
    destination_directory_path: None | str | Unset = UNSET
    formats: list[str] | None | Unset = UNSET
    keep_collection_structure: bool | None | Unset = False
    keep_parent_collection_structure: bool | None | Unset = False
    preferred_original_storage_id: None | Unset | UUID = UNSET
    restore_priority: (
        None | RestoreCollectionToStorageRequestSchemaRestorePriorityType1 | Unset
    ) = UNSET
    version_ids: list[UUID] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        all_versions: bool | None | Unset
        if isinstance(self.all_versions, Unset):
            all_versions = UNSET
        else:
            all_versions = self.all_versions

        destination_directory_path: None | str | Unset
        if isinstance(self.destination_directory_path, Unset):
            destination_directory_path = UNSET
        else:
            destination_directory_path = self.destination_directory_path

        formats: list[str] | None | Unset
        if isinstance(self.formats, Unset):
            formats = UNSET
        elif isinstance(self.formats, list):
            formats = self.formats

        else:
            formats = self.formats

        keep_collection_structure: bool | None | Unset
        if isinstance(self.keep_collection_structure, Unset):
            keep_collection_structure = UNSET
        else:
            keep_collection_structure = self.keep_collection_structure

        keep_parent_collection_structure: bool | None | Unset
        if isinstance(self.keep_parent_collection_structure, Unset):
            keep_parent_collection_structure = UNSET
        else:
            keep_parent_collection_structure = self.keep_parent_collection_structure

        preferred_original_storage_id: None | str | Unset
        if isinstance(self.preferred_original_storage_id, Unset):
            preferred_original_storage_id = UNSET
        elif isinstance(self.preferred_original_storage_id, UUID):
            preferred_original_storage_id = str(self.preferred_original_storage_id)
        else:
            preferred_original_storage_id = self.preferred_original_storage_id

        restore_priority: None | str | Unset
        if isinstance(self.restore_priority, Unset):
            restore_priority = UNSET
        elif isinstance(
            self.restore_priority,
            RestoreCollectionToStorageRequestSchemaRestorePriorityType1,
        ):
            restore_priority = self.restore_priority.value
        else:
            restore_priority = self.restore_priority

        version_ids: list[str] | None | Unset
        if isinstance(self.version_ids, Unset):
            version_ids = UNSET
        elif isinstance(self.version_ids, list):
            version_ids = []
            for version_ids_type_0_item_data in self.version_ids:
                version_ids_type_0_item = str(version_ids_type_0_item_data)
                version_ids.append(version_ids_type_0_item)

        else:
            version_ids = self.version_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )
        if all_versions is not UNSET:
            field_dict["all_versions"] = all_versions
        if destination_directory_path is not UNSET:
            field_dict["destination_directory_path"] = destination_directory_path
        if formats is not UNSET:
            field_dict["formats"] = formats
        if keep_collection_structure is not UNSET:
            field_dict["keep_collection_structure"] = keep_collection_structure
        if keep_parent_collection_structure is not UNSET:
            field_dict["keep_parent_collection_structure"] = (
                keep_parent_collection_structure
            )
        if preferred_original_storage_id is not UNSET:
            field_dict["preferred_original_storage_id"] = preferred_original_storage_id
        if restore_priority is not UNSET:
            field_dict["restore_priority"] = restore_priority
        if version_ids is not UNSET:
            field_dict["version_ids"] = version_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_all_versions(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        all_versions = _parse_all_versions(d.pop("all_versions", UNSET))

        def _parse_destination_directory_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_directory_path = _parse_destination_directory_path(
            d.pop("destination_directory_path", UNSET)
        )

        def _parse_formats(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                formats_type_0 = cast(list[str], data)

                return formats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        formats = _parse_formats(d.pop("formats", UNSET))

        def _parse_keep_collection_structure(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        keep_collection_structure = _parse_keep_collection_structure(
            d.pop("keep_collection_structure", UNSET)
        )

        def _parse_keep_parent_collection_structure(
            data: object,
        ) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        keep_parent_collection_structure = _parse_keep_parent_collection_structure(
            d.pop("keep_parent_collection_structure", UNSET)
        )

        def _parse_preferred_original_storage_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_original_storage_id_type_0 = UUID(data)

                return preferred_original_storage_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        preferred_original_storage_id = _parse_preferred_original_storage_id(
            d.pop("preferred_original_storage_id", UNSET)
        )

        def _parse_restore_priority(
            data: object,
        ) -> None | RestoreCollectionToStorageRequestSchemaRestorePriorityType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_restore_collection_to_storage_request_schema_restore_priority_type_1 = RestoreCollectionToStorageRequestSchemaRestorePriorityType1(
                    data
                )

                return componentsschemas_restore_collection_to_storage_request_schema_restore_priority_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | RestoreCollectionToStorageRequestSchemaRestorePriorityType1
                | Unset,
                data,
            )

        restore_priority = _parse_restore_priority(d.pop("restore_priority", UNSET))

        def _parse_version_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                version_ids_type_0 = []
                _version_ids_type_0 = data
                for version_ids_type_0_item_data in _version_ids_type_0:
                    version_ids_type_0_item = UUID(version_ids_type_0_item_data)

                    version_ids_type_0.append(version_ids_type_0_item)

                return version_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        version_ids = _parse_version_ids(d.pop("version_ids", UNSET))

        restore_collection_to_storage_request_schema = cls(
            id=id,
            all_versions=all_versions,
            destination_directory_path=destination_directory_path,
            formats=formats,
            keep_collection_structure=keep_collection_structure,
            keep_parent_collection_structure=keep_parent_collection_structure,
            preferred_original_storage_id=preferred_original_storage_id,
            restore_priority=restore_priority,
            version_ids=version_ids,
        )

        return restore_collection_to_storage_request_schema
