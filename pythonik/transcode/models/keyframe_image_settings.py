from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.keyframe_image_settings_type import KeyframeImageSettingsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyframeImageSettings")


@_attrs_define
class KeyframeImageSettings:
    """
    Attributes:
        name_suffix (None | str | Unset):
        set_as_custom_keyframe (bool | None | Unset):  Default: False.
        type_ (KeyframeImageSettingsType | None | Unset):
    """

    name_suffix: None | str | Unset = UNSET
    set_as_custom_keyframe: bool | None | Unset = False
    type_: KeyframeImageSettingsType | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name_suffix: None | str | Unset
        if isinstance(self.name_suffix, Unset):
            name_suffix = UNSET
        else:
            name_suffix = self.name_suffix

        set_as_custom_keyframe: bool | None | Unset
        if isinstance(self.set_as_custom_keyframe, Unset):
            set_as_custom_keyframe = UNSET
        else:
            set_as_custom_keyframe = self.set_as_custom_keyframe

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, KeyframeImageSettingsType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name_suffix is not UNSET:
            field_dict["name_suffix"] = name_suffix
        if set_as_custom_keyframe is not UNSET:
            field_dict["set_as_custom_keyframe"] = set_as_custom_keyframe
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name_suffix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_suffix = _parse_name_suffix(d.pop("name_suffix", UNSET))

        def _parse_set_as_custom_keyframe(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        set_as_custom_keyframe = _parse_set_as_custom_keyframe(
            d.pop("set_as_custom_keyframe", UNSET)
        )

        def _parse_type_(data: object) -> KeyframeImageSettingsType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = KeyframeImageSettingsType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyframeImageSettingsType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        keyframe_image_settings = cls(
            name_suffix=name_suffix,
            set_as_custom_keyframe=set_as_custom_keyframe,
            type_=type_,
        )

        keyframe_image_settings.additional_properties = d
        return keyframe_image_settings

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
