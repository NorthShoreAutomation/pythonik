from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.keyframe_settings_type import KeyframeSettingsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyframeSettings")


@_attrs_define
class KeyframeSettings:
    """
    Attributes:
        min_interval_ms (int | None | Unset):
        num_keyframes (int | None | Unset):  Default: 1.
        resolution (Any | Unset):
        timestamp_ms (int | None | Unset):
        type_ (KeyframeSettingsType | None | Unset):
    """

    min_interval_ms: int | None | Unset = UNSET
    num_keyframes: int | None | Unset = 1
    resolution: Any | Unset = UNSET
    timestamp_ms: int | None | Unset = UNSET
    type_: KeyframeSettingsType | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_interval_ms: int | None | Unset
        if isinstance(self.min_interval_ms, Unset):
            min_interval_ms = UNSET
        else:
            min_interval_ms = self.min_interval_ms

        num_keyframes: int | None | Unset
        if isinstance(self.num_keyframes, Unset):
            num_keyframes = UNSET
        else:
            num_keyframes = self.num_keyframes

        resolution = self.resolution

        timestamp_ms: int | None | Unset
        if isinstance(self.timestamp_ms, Unset):
            timestamp_ms = UNSET
        else:
            timestamp_ms = self.timestamp_ms

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, KeyframeSettingsType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_interval_ms is not UNSET:
            field_dict["min_interval_ms"] = min_interval_ms
        if num_keyframes is not UNSET:
            field_dict["num_keyframes"] = num_keyframes
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if timestamp_ms is not UNSET:
            field_dict["timestamp_ms"] = timestamp_ms
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_min_interval_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_interval_ms = _parse_min_interval_ms(d.pop("min_interval_ms", UNSET))

        def _parse_num_keyframes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        num_keyframes = _parse_num_keyframes(d.pop("num_keyframes", UNSET))

        resolution = d.pop("resolution", UNSET)

        def _parse_timestamp_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp_ms = _parse_timestamp_ms(d.pop("timestamp_ms", UNSET))

        def _parse_type_(data: object) -> KeyframeSettingsType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = KeyframeSettingsType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyframeSettingsType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        keyframe_settings = cls(
            min_interval_ms=min_interval_ms,
            num_keyframes=num_keyframes,
            resolution=resolution,
            timestamp_ms=timestamp_ms,
            type_=type_,
        )

        keyframe_settings.additional_properties = d
        return keyframe_settings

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
