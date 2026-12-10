from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.playlist_items_of_object_query_params_schema_object_type import (
    PlaylistItemsOfObjectQueryParamsSchemaObjectType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlaylistItemsOfObjectQueryParamsSchema")


@_attrs_define
class PlaylistItemsOfObjectQueryParamsSchema:
    """
    Attributes:
        object_id (UUID):
        object_type (PlaylistItemsOfObjectQueryParamsSchemaObjectType):
        version_id (None | str | Unset):
    """

    object_id: UUID
    object_type: PlaylistItemsOfObjectQueryParamsSchemaObjectType
    version_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_id = str(self.object_id)

        object_type = self.object_type.value

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object_id": object_id,
                "object_type": object_type,
            }
        )
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_id = UUID(d.pop("object_id"))

        object_type = PlaylistItemsOfObjectQueryParamsSchemaObjectType(
            d.pop("object_type")
        )

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("version_id", UNSET))

        playlist_items_of_object_query_params_schema = cls(
            object_id=object_id,
            object_type=object_type,
            version_id=version_id,
        )

        playlist_items_of_object_query_params_schema.additional_properties = d
        return playlist_items_of_object_query_params_schema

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
