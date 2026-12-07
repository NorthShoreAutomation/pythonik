from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.edit_proxy_settings_encode import EditProxySettingsEncode
from ..models.edit_proxy_settings_stereo_mapping import EditProxySettingsStereoMapping
from ..models.edit_proxy_settings_type import EditProxySettingsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="EditProxySettings")


@_attrs_define
class EditProxySettings:
    """
    Attributes:
        audio_bitrate (int | None | Unset):
        audio_codec (None | str | Unset):
        bitrate (int | None | Unset):
        encode (EditProxySettingsEncode | None | Unset):
        merge_tracks (bool | None | Unset):
        multichannel (bool | None | Unset):  Default: False.
        multichannel_allowed (bool | None | Unset):
        resolution (Any | Unset):
        scaling_method (None | str | Unset):
        stereo_mapping (EditProxySettingsStereoMapping | None | Unset):
        type_ (EditProxySettingsType | None | Unset):
    """

    audio_bitrate: int | None | Unset = UNSET
    audio_codec: None | str | Unset = UNSET
    bitrate: int | None | Unset = UNSET
    encode: EditProxySettingsEncode | None | Unset = UNSET
    merge_tracks: bool | None | Unset = UNSET
    multichannel: bool | None | Unset = False
    multichannel_allowed: bool | None | Unset = UNSET
    resolution: Any | Unset = UNSET
    scaling_method: None | str | Unset = UNSET
    stereo_mapping: EditProxySettingsStereoMapping | None | Unset = UNSET
    type_: EditProxySettingsType | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_bitrate: int | None | Unset
        if isinstance(self.audio_bitrate, Unset):
            audio_bitrate = UNSET
        else:
            audio_bitrate = self.audio_bitrate

        audio_codec: None | str | Unset
        if isinstance(self.audio_codec, Unset):
            audio_codec = UNSET
        else:
            audio_codec = self.audio_codec

        bitrate: int | None | Unset
        if isinstance(self.bitrate, Unset):
            bitrate = UNSET
        else:
            bitrate = self.bitrate

        encode: None | str | Unset
        if isinstance(self.encode, Unset):
            encode = UNSET
        elif isinstance(self.encode, EditProxySettingsEncode):
            encode = self.encode.value
        else:
            encode = self.encode

        merge_tracks: bool | None | Unset
        if isinstance(self.merge_tracks, Unset):
            merge_tracks = UNSET
        else:
            merge_tracks = self.merge_tracks

        multichannel: bool | None | Unset
        if isinstance(self.multichannel, Unset):
            multichannel = UNSET
        else:
            multichannel = self.multichannel

        multichannel_allowed: bool | None | Unset
        if isinstance(self.multichannel_allowed, Unset):
            multichannel_allowed = UNSET
        else:
            multichannel_allowed = self.multichannel_allowed

        resolution = self.resolution

        scaling_method: None | str | Unset
        if isinstance(self.scaling_method, Unset):
            scaling_method = UNSET
        else:
            scaling_method = self.scaling_method

        stereo_mapping: None | str | Unset
        if isinstance(self.stereo_mapping, Unset):
            stereo_mapping = UNSET
        elif isinstance(self.stereo_mapping, EditProxySettingsStereoMapping):
            stereo_mapping = self.stereo_mapping.value
        else:
            stereo_mapping = self.stereo_mapping

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, EditProxySettingsType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_bitrate is not UNSET:
            field_dict["audio_bitrate"] = audio_bitrate
        if audio_codec is not UNSET:
            field_dict["audio_codec"] = audio_codec
        if bitrate is not UNSET:
            field_dict["bitrate"] = bitrate
        if encode is not UNSET:
            field_dict["encode"] = encode
        if merge_tracks is not UNSET:
            field_dict["merge_tracks"] = merge_tracks
        if multichannel is not UNSET:
            field_dict["multichannel"] = multichannel
        if multichannel_allowed is not UNSET:
            field_dict["multichannel_allowed"] = multichannel_allowed
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if scaling_method is not UNSET:
            field_dict["scaling_method"] = scaling_method
        if stereo_mapping is not UNSET:
            field_dict["stereo_mapping"] = stereo_mapping
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_audio_bitrate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        audio_bitrate = _parse_audio_bitrate(d.pop("audio_bitrate", UNSET))

        def _parse_audio_codec(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audio_codec = _parse_audio_codec(d.pop("audio_codec", UNSET))

        def _parse_bitrate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bitrate = _parse_bitrate(d.pop("bitrate", UNSET))

        def _parse_encode(data: object) -> EditProxySettingsEncode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                encode_type_1 = EditProxySettingsEncode(data)

                return encode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxySettingsEncode | None | Unset, data)

        encode = _parse_encode(d.pop("encode", UNSET))

        def _parse_merge_tracks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        merge_tracks = _parse_merge_tracks(d.pop("merge_tracks", UNSET))

        def _parse_multichannel(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multichannel = _parse_multichannel(d.pop("multichannel", UNSET))

        def _parse_multichannel_allowed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multichannel_allowed = _parse_multichannel_allowed(
            d.pop("multichannel_allowed", UNSET)
        )

        resolution = d.pop("resolution", UNSET)

        def _parse_scaling_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scaling_method = _parse_scaling_method(d.pop("scaling_method", UNSET))

        def _parse_stereo_mapping(
            data: object,
        ) -> EditProxySettingsStereoMapping | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stereo_mapping_type_1 = EditProxySettingsStereoMapping(data)

                return stereo_mapping_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxySettingsStereoMapping | None | Unset, data)

        stereo_mapping = _parse_stereo_mapping(d.pop("stereo_mapping", UNSET))

        def _parse_type_(data: object) -> EditProxySettingsType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = EditProxySettingsType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxySettingsType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        edit_proxy_settings = cls(
            audio_bitrate=audio_bitrate,
            audio_codec=audio_codec,
            bitrate=bitrate,
            encode=encode,
            merge_tracks=merge_tracks,
            multichannel=multichannel,
            multichannel_allowed=multichannel_allowed,
            resolution=resolution,
            scaling_method=scaling_method,
            stereo_mapping=stereo_mapping,
            type_=type_,
        )

        edit_proxy_settings.additional_properties = d
        return edit_proxy_settings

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
