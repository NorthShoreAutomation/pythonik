from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UserByExternalIdSchema")


@_attrs_define
class UserByExternalIdSchema:
    """
    Attributes:
        scim_external_id (None | str):
    """

    scim_external_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scim_external_id: None | str
        scim_external_id = self.scim_external_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scim_external_id": scim_external_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_scim_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scim_external_id = _parse_scim_external_id(d.pop("scim_external_id"))

        user_by_external_id_schema = cls(
            scim_external_id=scim_external_id,
        )

        user_by_external_id_schema.additional_properties = d
        return user_by_external_id_schema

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
