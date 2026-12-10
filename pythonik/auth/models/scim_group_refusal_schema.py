from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SCIMGroupRefusalSchema")


@_attrs_define
class SCIMGroupRefusalSchema:
    """
    Attributes:
        identity_provider_id (None | Unset | UUID):
        reason (None | str | Unset):
        scim_config_id (None | Unset | UUID):
        scim_config_name (None | str | Unset):
    """

    identity_provider_id: None | Unset | UUID = UNSET
    reason: None | str | Unset = UNSET
    scim_config_id: None | Unset | UUID = UNSET
    scim_config_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_provider_id: None | str | Unset
        if isinstance(self.identity_provider_id, Unset):
            identity_provider_id = UNSET
        elif isinstance(self.identity_provider_id, UUID):
            identity_provider_id = str(self.identity_provider_id)
        else:
            identity_provider_id = self.identity_provider_id

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        scim_config_id: None | str | Unset
        if isinstance(self.scim_config_id, Unset):
            scim_config_id = UNSET
        elif isinstance(self.scim_config_id, UUID):
            scim_config_id = str(self.scim_config_id)
        else:
            scim_config_id = self.scim_config_id

        scim_config_name: None | str | Unset
        if isinstance(self.scim_config_name, Unset):
            scim_config_name = UNSET
        else:
            scim_config_name = self.scim_config_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_provider_id is not UNSET:
            field_dict["identity_provider_id"] = identity_provider_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if scim_config_id is not UNSET:
            field_dict["scim_config_id"] = scim_config_id
        if scim_config_name is not UNSET:
            field_dict["scim_config_name"] = scim_config_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_identity_provider_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identity_provider_id_type_0 = UUID(data)

                return identity_provider_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        identity_provider_id = _parse_identity_provider_id(
            d.pop("identity_provider_id", UNSET)
        )

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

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

        def _parse_scim_config_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scim_config_name = _parse_scim_config_name(d.pop("scim_config_name", UNSET))

        scim_group_refusal_schema = cls(
            identity_provider_id=identity_provider_id,
            reason=reason,
            scim_config_id=scim_config_id,
            scim_config_name=scim_config_name,
        )

        scim_group_refusal_schema.additional_properties = d
        return scim_group_refusal_schema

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
