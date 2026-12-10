from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.f_fmpeg_settings_schema_scaling_method import (
    FFmpegSettingsSchemaScalingMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="FFmpegSettingsSchema")


@_attrs_define
class FFmpegSettingsSchema:
    """
    Attributes:
        audio_bitrate (int | None | Unset):
        bitrate (int | None | Unset):
        data (None | str | Unset):
        edit_proxy_folder (None | str | Unset):
        enable_media_understanding (bool | None | Unset): Add Iconik Media Understanding to next-generation transcodes.
            Returned as false when not available for the domain. Default: True.
        enable_multi_channel_audio (bool | None | Unset):
        exclude_patterns (list[str] | None | Unset):
        hdr_brightness (float | None | Unset):
        hdr_contrast (float | None | Unset):
        hdr_gamma (float | None | Unset):
        hdr_saturation (float | None | Unset):
        hdr_tonemap_desat (float | None | Unset):
        hdr_tonemap_peak (float | None | Unset):
        include_patterns (list[str] | None | Unset):
        local (bool | None | Unset):
        merge_multichannel_audio_tracks (bool | None | Unset):  Default: True.
        overlay_coordinates (None | str | Unset):
        overlay_url (None | str | Unset):
        priority (int | None | Unset):
        scaling_method (FFmpegSettingsSchemaScalingMethod | None | Unset):
        use_next_generation_transcoder (bool | None | Unset): Use the next-generation transcoder. Returned as false when
            not available for the domain. Default: True.
        width (int | None | Unset):
    """

    audio_bitrate: int | None | Unset = UNSET
    bitrate: int | None | Unset = UNSET
    data: None | str | Unset = UNSET
    edit_proxy_folder: None | str | Unset = UNSET
    enable_media_understanding: bool | None | Unset = True
    enable_multi_channel_audio: bool | None | Unset = UNSET
    exclude_patterns: list[str] | None | Unset = UNSET
    hdr_brightness: float | None | Unset = UNSET
    hdr_contrast: float | None | Unset = UNSET
    hdr_gamma: float | None | Unset = UNSET
    hdr_saturation: float | None | Unset = UNSET
    hdr_tonemap_desat: float | None | Unset = UNSET
    hdr_tonemap_peak: float | None | Unset = UNSET
    include_patterns: list[str] | None | Unset = UNSET
    local: bool | None | Unset = UNSET
    merge_multichannel_audio_tracks: bool | None | Unset = True
    overlay_coordinates: None | str | Unset = UNSET
    overlay_url: None | str | Unset = UNSET
    priority: int | None | Unset = UNSET
    scaling_method: FFmpegSettingsSchemaScalingMethod | None | Unset = UNSET
    use_next_generation_transcoder: bool | None | Unset = True
    width: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        data: None | str | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        else:
            data = self.data

        edit_proxy_folder: None | str | Unset
        if isinstance(self.edit_proxy_folder, Unset):
            edit_proxy_folder = UNSET
        else:
            edit_proxy_folder = self.edit_proxy_folder

        enable_media_understanding: bool | None | Unset
        if isinstance(self.enable_media_understanding, Unset):
            enable_media_understanding = UNSET
        else:
            enable_media_understanding = self.enable_media_understanding

        enable_multi_channel_audio: bool | None | Unset
        if isinstance(self.enable_multi_channel_audio, Unset):
            enable_multi_channel_audio = UNSET
        else:
            enable_multi_channel_audio = self.enable_multi_channel_audio

        exclude_patterns: list[str] | None | Unset
        if isinstance(self.exclude_patterns, Unset):
            exclude_patterns = UNSET
        elif isinstance(self.exclude_patterns, list):
            exclude_patterns = self.exclude_patterns

        else:
            exclude_patterns = self.exclude_patterns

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

        include_patterns: list[str] | None | Unset
        if isinstance(self.include_patterns, Unset):
            include_patterns = UNSET
        elif isinstance(self.include_patterns, list):
            include_patterns = self.include_patterns

        else:
            include_patterns = self.include_patterns

        local: bool | None | Unset
        if isinstance(self.local, Unset):
            local = UNSET
        else:
            local = self.local

        merge_multichannel_audio_tracks: bool | None | Unset
        if isinstance(self.merge_multichannel_audio_tracks, Unset):
            merge_multichannel_audio_tracks = UNSET
        else:
            merge_multichannel_audio_tracks = self.merge_multichannel_audio_tracks

        overlay_coordinates: None | str | Unset
        if isinstance(self.overlay_coordinates, Unset):
            overlay_coordinates = UNSET
        else:
            overlay_coordinates = self.overlay_coordinates

        overlay_url: None | str | Unset
        if isinstance(self.overlay_url, Unset):
            overlay_url = UNSET
        else:
            overlay_url = self.overlay_url

        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        scaling_method: None | str | Unset
        if isinstance(self.scaling_method, Unset):
            scaling_method = UNSET
        elif isinstance(self.scaling_method, FFmpegSettingsSchemaScalingMethod):
            scaling_method = self.scaling_method.value
        else:
            scaling_method = self.scaling_method

        use_next_generation_transcoder: bool | None | Unset
        if isinstance(self.use_next_generation_transcoder, Unset):
            use_next_generation_transcoder = UNSET
        else:
            use_next_generation_transcoder = self.use_next_generation_transcoder

        width: int | None | Unset
        if isinstance(self.width, Unset):
            width = UNSET
        else:
            width = self.width

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_bitrate is not UNSET:
            field_dict["audio_bitrate"] = audio_bitrate
        if bitrate is not UNSET:
            field_dict["bitrate"] = bitrate
        if data is not UNSET:
            field_dict["data"] = data
        if edit_proxy_folder is not UNSET:
            field_dict["edit_proxy_folder"] = edit_proxy_folder
        if enable_media_understanding is not UNSET:
            field_dict["enable_media_understanding"] = enable_media_understanding
        if enable_multi_channel_audio is not UNSET:
            field_dict["enable_multi_channel_audio"] = enable_multi_channel_audio
        if exclude_patterns is not UNSET:
            field_dict["exclude_patterns"] = exclude_patterns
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
        if include_patterns is not UNSET:
            field_dict["include_patterns"] = include_patterns
        if local is not UNSET:
            field_dict["local"] = local
        if merge_multichannel_audio_tracks is not UNSET:
            field_dict["merge_multichannel_audio_tracks"] = (
                merge_multichannel_audio_tracks
            )
        if overlay_coordinates is not UNSET:
            field_dict["overlay_coordinates"] = overlay_coordinates
        if overlay_url is not UNSET:
            field_dict["overlay_url"] = overlay_url
        if priority is not UNSET:
            field_dict["priority"] = priority
        if scaling_method is not UNSET:
            field_dict["scaling_method"] = scaling_method
        if use_next_generation_transcoder is not UNSET:
            field_dict["use_next_generation_transcoder"] = (
                use_next_generation_transcoder
            )
        if width is not UNSET:
            field_dict["width"] = width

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

        def _parse_bitrate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bitrate = _parse_bitrate(d.pop("bitrate", UNSET))

        def _parse_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        def _parse_edit_proxy_folder(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        edit_proxy_folder = _parse_edit_proxy_folder(d.pop("edit_proxy_folder", UNSET))

        def _parse_enable_media_understanding(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_media_understanding = _parse_enable_media_understanding(
            d.pop("enable_media_understanding", UNSET)
        )

        def _parse_enable_multi_channel_audio(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_multi_channel_audio = _parse_enable_multi_channel_audio(
            d.pop("enable_multi_channel_audio", UNSET)
        )

        def _parse_exclude_patterns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_patterns_type_0 = cast(list[str], data)

                return exclude_patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        exclude_patterns = _parse_exclude_patterns(d.pop("exclude_patterns", UNSET))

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

        def _parse_include_patterns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                include_patterns_type_0 = cast(list[str], data)

                return include_patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        include_patterns = _parse_include_patterns(d.pop("include_patterns", UNSET))

        def _parse_local(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        local = _parse_local(d.pop("local", UNSET))

        def _parse_merge_multichannel_audio_tracks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        merge_multichannel_audio_tracks = _parse_merge_multichannel_audio_tracks(
            d.pop("merge_multichannel_audio_tracks", UNSET)
        )

        def _parse_overlay_coordinates(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overlay_coordinates = _parse_overlay_coordinates(
            d.pop("overlay_coordinates", UNSET)
        )

        def _parse_overlay_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overlay_url = _parse_overlay_url(d.pop("overlay_url", UNSET))

        def _parse_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

        def _parse_scaling_method(
            data: object,
        ) -> FFmpegSettingsSchemaScalingMethod | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scaling_method_type_1 = FFmpegSettingsSchemaScalingMethod(data)

                return scaling_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FFmpegSettingsSchemaScalingMethod | None | Unset, data)

        scaling_method = _parse_scaling_method(d.pop("scaling_method", UNSET))

        def _parse_use_next_generation_transcoder(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_next_generation_transcoder = _parse_use_next_generation_transcoder(
            d.pop("use_next_generation_transcoder", UNSET)
        )

        def _parse_width(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        width = _parse_width(d.pop("width", UNSET))

        f_fmpeg_settings_schema = cls(
            audio_bitrate=audio_bitrate,
            bitrate=bitrate,
            data=data,
            edit_proxy_folder=edit_proxy_folder,
            enable_media_understanding=enable_media_understanding,
            enable_multi_channel_audio=enable_multi_channel_audio,
            exclude_patterns=exclude_patterns,
            hdr_brightness=hdr_brightness,
            hdr_contrast=hdr_contrast,
            hdr_gamma=hdr_gamma,
            hdr_saturation=hdr_saturation,
            hdr_tonemap_desat=hdr_tonemap_desat,
            hdr_tonemap_peak=hdr_tonemap_peak,
            include_patterns=include_patterns,
            local=local,
            merge_multichannel_audio_tracks=merge_multichannel_audio_tracks,
            overlay_coordinates=overlay_coordinates,
            overlay_url=overlay_url,
            priority=priority,
            scaling_method=scaling_method,
            use_next_generation_transcoder=use_next_generation_transcoder,
            width=width,
        )

        f_fmpeg_settings_schema.additional_properties = d
        return f_fmpeg_settings_schema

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
