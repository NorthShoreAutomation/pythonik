from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProfileGroup")


@_attrs_define
class ProfileGroup:
    """
    Attributes:
        profiles (list[int]):
        title (str):
        input_from (None | str | Unset):
    """

    profiles: list[int]
    title: str
    input_from: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profiles = self.profiles

        title = self.title

        input_from: None | str | Unset
        if isinstance(self.input_from, Unset):
            input_from = UNSET
        else:
            input_from = self.input_from

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "profiles": profiles,
                "title": title,
            }
        )
        if input_from is not UNSET:
            field_dict["input_from"] = input_from

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        profiles = cast(list[int], d.pop("profiles"))

        title = d.pop("title")

        def _parse_input_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        input_from = _parse_input_from(d.pop("input_from", UNSET))

        profile_group = cls(
            profiles=profiles,
            title=title,
            input_from=input_from,
        )

        profile_group.additional_properties = d
        return profile_group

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
