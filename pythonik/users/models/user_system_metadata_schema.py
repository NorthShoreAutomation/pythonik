from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserSystemMetadataSchema")


@_attrs_define
class UserSystemMetadataSchema:
    """
    Attributes:
        saml_created (bool | None | Unset):
        scim_external_id (None | str | Unset):
    """

    saml_created: bool | None | Unset = UNSET
    scim_external_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        saml_created: bool | None | Unset
        if isinstance(self.saml_created, Unset):
            saml_created = UNSET
        else:
            saml_created = self.saml_created

        scim_external_id: None | str | Unset
        if isinstance(self.scim_external_id, Unset):
            scim_external_id = UNSET
        else:
            scim_external_id = self.scim_external_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if saml_created is not UNSET:
            field_dict["saml_created"] = saml_created
        if scim_external_id is not UNSET:
            field_dict["scim_external_id"] = scim_external_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_saml_created(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        saml_created = _parse_saml_created(d.pop("saml_created", UNSET))

        def _parse_scim_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scim_external_id = _parse_scim_external_id(d.pop("scim_external_id", UNSET))

        user_system_metadata_schema = cls(
            saml_created=saml_created,
            scim_external_id=scim_external_id,
        )

        user_system_metadata_schema.additional_properties = d
        return user_system_metadata_schema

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
