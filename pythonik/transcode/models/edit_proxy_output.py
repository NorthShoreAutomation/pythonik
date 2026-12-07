from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.edit_proxy_output_delivery_format import EditProxyOutputDeliveryFormat
from ..models.edit_proxy_output_type import EditProxyOutputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="EditProxyOutput")


@_attrs_define
class EditProxyOutput:
    """
    Attributes:
        delivery_format (EditProxyOutputDeliveryFormat | None | Unset):
        directory_path (None | str | Unset):
        format_name (None | str | Unset):  Default: 'PPRO_PROXY'.
        id (None | str | Unset):
        storage_id (None | str | Unset):
        suffix (None | str | Unset):
        type_ (EditProxyOutputType | None | Unset):
    """

    delivery_format: EditProxyOutputDeliveryFormat | None | Unset = UNSET
    directory_path: None | str | Unset = UNSET
    format_name: None | str | Unset = "PPRO_PROXY"
    id: None | str | Unset = UNSET
    storage_id: None | str | Unset = UNSET
    suffix: None | str | Unset = UNSET
    type_: EditProxyOutputType | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_format: None | str | Unset
        if isinstance(self.delivery_format, Unset):
            delivery_format = UNSET
        elif isinstance(self.delivery_format, EditProxyOutputDeliveryFormat):
            delivery_format = self.delivery_format.value
        else:
            delivery_format = self.delivery_format

        directory_path: None | str | Unset
        if isinstance(self.directory_path, Unset):
            directory_path = UNSET
        else:
            directory_path = self.directory_path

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

        storage_id: None | str | Unset
        if isinstance(self.storage_id, Unset):
            storage_id = UNSET
        else:
            storage_id = self.storage_id

        suffix: None | str | Unset
        if isinstance(self.suffix, Unset):
            suffix = UNSET
        else:
            suffix = self.suffix

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, EditProxyOutputType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if delivery_format is not UNSET:
            field_dict["delivery_format"] = delivery_format
        if directory_path is not UNSET:
            field_dict["directory_path"] = directory_path
        if format_name is not UNSET:
            field_dict["format_name"] = format_name
        if id is not UNSET:
            field_dict["id"] = id
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id
        if suffix is not UNSET:
            field_dict["suffix"] = suffix
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_delivery_format(
            data: object,
        ) -> EditProxyOutputDeliveryFormat | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_format_type_1 = EditProxyOutputDeliveryFormat(data)

                return delivery_format_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxyOutputDeliveryFormat | None | Unset, data)

        delivery_format = _parse_delivery_format(d.pop("delivery_format", UNSET))

        def _parse_directory_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directory_path = _parse_directory_path(d.pop("directory_path", UNSET))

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

        def _parse_storage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_id = _parse_storage_id(d.pop("storage_id", UNSET))

        def _parse_suffix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suffix = _parse_suffix(d.pop("suffix", UNSET))

        def _parse_type_(data: object) -> EditProxyOutputType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = EditProxyOutputType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxyOutputType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        edit_proxy_output = cls(
            delivery_format=delivery_format,
            directory_path=directory_path,
            format_name=format_name,
            id=id,
            storage_id=storage_id,
            suffix=suffix,
            type_=type_,
        )

        edit_proxy_output.additional_properties = d
        return edit_proxy_output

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
