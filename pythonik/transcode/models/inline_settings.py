from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.inline_settings_type import InlineSettingsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="InlineSettings")


@_attrs_define
class InlineSettings:
    """
    Attributes:
        type_ (InlineSettingsType):
        audio_bitrate (int | None | Unset):
        bitrate (int | None | Unset):
        enable_multi_channel_audio (bool | None | Unset):
        hdr_brightness (float | None | Unset):
        hdr_contrast (float | None | Unset):
        hdr_gamma (float | None | Unset):
        hdr_saturation (float | None | Unset):
        hdr_tonemap_desat (float | None | Unset):
        hdr_tonemap_peak (float | None | Unset):
        merge_multichannel_audio_tracks (bool | None | Unset):
        scaling_method (None | str | Unset):
        width (int | None | Unset):
        wm_video_variants (None | str | Unset):
    """

    type_: InlineSettingsType
    audio_bitrate: int | None | Unset = UNSET
    bitrate: int | None | Unset = UNSET
    enable_multi_channel_audio: bool | None | Unset = UNSET
    hdr_brightness: float | None | Unset = UNSET
    hdr_contrast: float | None | Unset = UNSET
    hdr_gamma: float | None | Unset = UNSET
    hdr_saturation: float | None | Unset = UNSET
    hdr_tonemap_desat: float | None | Unset = UNSET
    hdr_tonemap_peak: float | None | Unset = UNSET
    merge_multichannel_audio_tracks: bool | None | Unset = UNSET
    scaling_method: None | str | Unset = UNSET
    width: int | None | Unset = UNSET
    wm_video_variants: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        audio_bitrate: int | None | Unset
        if isinstance(self.audio_bitrate, Unset):
            audio_bitrate = UNSET
        else:
            audio_bitrate = self.audio_bitrate

        bitrate: int | None | Unset
        if isinstance(self.bitrate, Unset):
            bitrate = UNSET
        else:
            bitrate = self.bitrate

        enable_multi_channel_audio: bool | None | Unset
        if isinstance(self.enable_multi_channel_audio, Unset):
            enable_multi_channel_audio = UNSET
        else:
            enable_multi_channel_audio = self.enable_multi_channel_audio

        hdr_brightness: float | None | Unset
        if isinstance(self.hdr_brightness, Unset):
            hdr_brightness = UNSET
        else:
            hdr_brightness = self.hdr_brightness

        hdr_contrast: float | None | Unset
        if isinstance(self.hdr_contrast, Unset):
            hdr_contrast = UNSET
        else:
            hdr_contrast = self.hdr_contrast

        hdr_gamma: float | None | Unset
        if isinstance(self.hdr_gamma, Unset):
            hdr_gamma = UNSET
        else:
            hdr_gamma = self.hdr_gamma

        hdr_saturation: float | None | Unset
        if isinstance(self.hdr_saturation, Unset):
            hdr_saturation = UNSET
        else:
            hdr_saturation = self.hdr_saturation

        hdr_tonemap_desat: float | None | Unset
        if isinstance(self.hdr_tonemap_desat, Unset):
            hdr_tonemap_desat = UNSET
        else:
            hdr_tonemap_desat = self.hdr_tonemap_desat

        hdr_tonemap_peak: float | None | Unset
        if isinstance(self.hdr_tonemap_peak, Unset):
            hdr_tonemap_peak = UNSET
        else:
            hdr_tonemap_peak = self.hdr_tonemap_peak

        merge_multichannel_audio_tracks: bool | None | Unset
        if isinstance(self.merge_multichannel_audio_tracks, Unset):
            merge_multichannel_audio_tracks = UNSET
        else:
            merge_multichannel_audio_tracks = self.merge_multichannel_audio_tracks

        scaling_method: None | str | Unset
        if isinstance(self.scaling_method, Unset):
            scaling_method = UNSET
        else:
            scaling_method = self.scaling_method

        width: int | None | Unset
        if isinstance(self.width, Unset):
            width = UNSET
        else:
            width = self.width

        wm_video_variants: None | str | Unset
        if isinstance(self.wm_video_variants, Unset):
            wm_video_variants = UNSET
        else:
            wm_video_variants = self.wm_video_variants

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if audio_bitrate is not UNSET:
            field_dict["audio_bitrate"] = audio_bitrate
        if bitrate is not UNSET:
            field_dict["bitrate"] = bitrate
        if enable_multi_channel_audio is not UNSET:
            field_dict["enable_multi_channel_audio"] = enable_multi_channel_audio
        if hdr_brightness is not UNSET:
            field_dict["hdr_brightness"] = hdr_brightness
        if hdr_contrast is not UNSET:
            field_dict["hdr_contrast"] = hdr_contrast
        if hdr_gamma is not UNSET:
            field_dict["hdr_gamma"] = hdr_gamma
        if hdr_saturation is not UNSET:
            field_dict["hdr_saturation"] = hdr_saturation
        if hdr_tonemap_desat is not UNSET:
            field_dict["hdr_tonemap_desat"] = hdr_tonemap_desat
        if hdr_tonemap_peak is not UNSET:
            field_dict["hdr_tonemap_peak"] = hdr_tonemap_peak
        if merge_multichannel_audio_tracks is not UNSET:
            field_dict["merge_multichannel_audio_tracks"] = (
                merge_multichannel_audio_tracks
            )
        if scaling_method is not UNSET:
            field_dict["scaling_method"] = scaling_method
        if width is not UNSET:
            field_dict["width"] = width
        if wm_video_variants is not UNSET:
            field_dict["wm_video_variants"] = wm_video_variants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = InlineSettingsType(d.pop("type"))

        def _parse_audio_bitrate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        audio_bitrate = _parse_audio_bitrate(d.pop("audio_bitrate", UNSET))

        def _parse_bitrate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bitrate = _parse_bitrate(d.pop("bitrate", UNSET))

        def _parse_enable_multi_channel_audio(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_multi_channel_audio = _parse_enable_multi_channel_audio(
            d.pop("enable_multi_channel_audio", UNSET)
        )

        def _parse_hdr_brightness(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_brightness = _parse_hdr_brightness(d.pop("hdr_brightness", UNSET))

        def _parse_hdr_contrast(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_contrast = _parse_hdr_contrast(d.pop("hdr_contrast", UNSET))

        def _parse_hdr_gamma(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_gamma = _parse_hdr_gamma(d.pop("hdr_gamma", UNSET))

        def _parse_hdr_saturation(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_saturation = _parse_hdr_saturation(d.pop("hdr_saturation", UNSET))

        def _parse_hdr_tonemap_desat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_tonemap_desat = _parse_hdr_tonemap_desat(d.pop("hdr_tonemap_desat", UNSET))

        def _parse_hdr_tonemap_peak(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hdr_tonemap_peak = _parse_hdr_tonemap_peak(d.pop("hdr_tonemap_peak", UNSET))

        def _parse_merge_multichannel_audio_tracks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        merge_multichannel_audio_tracks = _parse_merge_multichannel_audio_tracks(
            d.pop("merge_multichannel_audio_tracks", UNSET)
        )

        def _parse_scaling_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scaling_method = _parse_scaling_method(d.pop("scaling_method", UNSET))

        def _parse_width(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        width = _parse_width(d.pop("width", UNSET))

        def _parse_wm_video_variants(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wm_video_variants = _parse_wm_video_variants(d.pop("wm_video_variants", UNSET))

        inline_settings = cls(
            type_=type_,
            audio_bitrate=audio_bitrate,
            bitrate=bitrate,
            enable_multi_channel_audio=enable_multi_channel_audio,
            hdr_brightness=hdr_brightness,
            hdr_contrast=hdr_contrast,
            hdr_gamma=hdr_gamma,
            hdr_saturation=hdr_saturation,
            hdr_tonemap_desat=hdr_tonemap_desat,
            hdr_tonemap_peak=hdr_tonemap_peak,
            merge_multichannel_audio_tracks=merge_multichannel_audio_tracks,
            scaling_method=scaling_method,
            width=width,
            wm_video_variants=wm_video_variants,
        )

        inline_settings.additional_properties = d
        return inline_settings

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
