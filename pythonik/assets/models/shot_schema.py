from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShotSchema")


@_attrs_define
class ShotSchema:
    """
    Attributes:
        keyframe_ts (int | None | Unset):
    """

    keyframe_ts: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        keyframe_ts: int | None | Unset
        if isinstance(self.keyframe_ts, Unset):
            keyframe_ts = UNSET
        else:
            keyframe_ts = self.keyframe_ts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if keyframe_ts is not UNSET:
            field_dict["keyframe_ts"] = keyframe_ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_keyframe_ts(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        keyframe_ts = _parse_keyframe_ts(d.pop("keyframe_ts", UNSET))

        shot_schema = cls(
            keyframe_ts=keyframe_ts,
        )

        shot_schema.additional_properties = d
        return shot_schema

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
