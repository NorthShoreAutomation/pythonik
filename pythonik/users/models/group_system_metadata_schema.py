from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GroupSystemMetadataSchema")


@_attrs_define
class GroupSystemMetadataSchema:
    """
    Attributes:
        scim_config_id (None | Unset | UUID):
        scim_created (bool | None | Unset):
        scim_external_id (None | str | Unset):
    """

    scim_config_id: None | Unset | UUID = UNSET
    scim_created: bool | None | Unset = UNSET
    scim_external_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scim_config_id: None | str | Unset
        if isinstance(self.scim_config_id, Unset):
            scim_config_id = UNSET
        elif isinstance(self.scim_config_id, UUID):
            scim_config_id = str(self.scim_config_id)
        else:
            scim_config_id = self.scim_config_id

        scim_created: bool | None | Unset
        if isinstance(self.scim_created, Unset):
            scim_created = UNSET
        else:
            scim_created = self.scim_created

        scim_external_id: None | str | Unset
        if isinstance(self.scim_external_id, Unset):
            scim_external_id = UNSET
        else:
            scim_external_id = self.scim_external_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scim_config_id is not UNSET:
            field_dict["scim_config_id"] = scim_config_id
        if scim_created is not UNSET:
            field_dict["scim_created"] = scim_created
        if scim_external_id is not UNSET:
            field_dict["scim_external_id"] = scim_external_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_scim_config_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scim_config_id_type_0 = UUID(data)

                return scim_config_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        scim_config_id = _parse_scim_config_id(d.pop("scim_config_id", UNSET))

        def _parse_scim_created(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        scim_created = _parse_scim_created(d.pop("scim_created", UNSET))

        def _parse_scim_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scim_external_id = _parse_scim_external_id(d.pop("scim_external_id", UNSET))

        group_system_metadata_schema = cls(
            scim_config_id=scim_config_id,
            scim_created=scim_created,
            scim_external_id=scim_external_id,
        )

        group_system_metadata_schema.additional_properties = d
        return group_system_metadata_schema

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
