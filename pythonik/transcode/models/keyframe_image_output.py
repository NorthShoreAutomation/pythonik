from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.keyframe_image_output_delivery_format import (
    KeyframeImageOutputDeliveryFormat,
)
from ..models.keyframe_image_output_type import KeyframeImageOutputType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.keyframe_image_settings import KeyframeImageSettings


T = TypeVar("T", bound="KeyframeImageOutput")


@_attrs_define
class KeyframeImageOutput:
    """
    Attributes:
        type_ (KeyframeImageOutputType):
        delivery_format (KeyframeImageOutputDeliveryFormat | None | Unset):
        format_name (None | str | Unset):
        id (None | str | Unset):
        record_id (None | str | Unset):
        settings (KeyframeImageSettings | None | Unset):
        storage_id (None | str | Unset):
    """

    type_: KeyframeImageOutputType
    delivery_format: KeyframeImageOutputDeliveryFormat | None | Unset = UNSET
    format_name: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    record_id: None | str | Unset = UNSET
    settings: KeyframeImageSettings | None | Unset = UNSET
    storage_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.keyframe_image_settings import KeyframeImageSettings

        type_ = self.type_.value

        delivery_format: None | str | Unset
        if isinstance(self.delivery_format, Unset):
            delivery_format = UNSET
        elif isinstance(self.delivery_format, KeyframeImageOutputDeliveryFormat):
            delivery_format = self.delivery_format.value
        else:
            delivery_format = self.delivery_format

        format_name: None | str | Unset
        if isinstance(self.format_name, Unset):
            format_name = UNSET
        else:
            format_name = self.format_name

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        record_id: None | str | Unset
        if isinstance(self.record_id, Unset):
            record_id = UNSET
        else:
            record_id = self.record_id

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, KeyframeImageSettings):
            settings = self.settings.to_dict()
        else:
            settings = self.settings

        storage_id: None | str | Unset
        if isinstance(self.storage_id, Unset):
            storage_id = UNSET
        else:
            storage_id = self.storage_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if delivery_format is not UNSET:
            field_dict["delivery_format"] = delivery_format
        if format_name is not UNSET:
            field_dict["format_name"] = format_name
        if id is not UNSET:
            field_dict["id"] = id
        if record_id is not UNSET:
            field_dict["record_id"] = record_id
        if settings is not UNSET:
            field_dict["settings"] = settings
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.keyframe_image_settings import KeyframeImageSettings

        d = dict(src_dict)
        type_ = KeyframeImageOutputType(d.pop("type"))

        def _parse_delivery_format(
            data: object,
        ) -> KeyframeImageOutputDeliveryFormat | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_format_type_1 = KeyframeImageOutputDeliveryFormat(data)

                return delivery_format_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyframeImageOutputDeliveryFormat | None | Unset, data)

        delivery_format = _parse_delivery_format(d.pop("delivery_format", UNSET))

        def _parse_format_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        format_name = _parse_format_name(d.pop("format_name", UNSET))

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_record_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        record_id = _parse_record_id(d.pop("record_id", UNSET))

        def _parse_settings(data: object) -> KeyframeImageSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_1 = KeyframeImageSettings.from_dict(data)

                return settings_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyframeImageSettings | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        def _parse_storage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_id = _parse_storage_id(d.pop("storage_id", UNSET))

        keyframe_image_output = cls(
            type_=type_,
            delivery_format=delivery_format,
            format_name=format_name,
            id=id,
            record_id=record_id,
            settings=settings,
            storage_id=storage_id,
        )

        keyframe_image_output.additional_properties = d
        return keyframe_image_output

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
