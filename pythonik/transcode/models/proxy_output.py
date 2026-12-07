from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.proxy_output_delivery_format import ProxyOutputDeliveryFormat
from ..models.proxy_output_type import ProxyOutputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProxyOutput")


@_attrs_define
class ProxyOutput:
    """
    Attributes:
        delivery_format (ProxyOutputDeliveryFormat):
        type_ (ProxyOutputType):
        format_name (None | str | Unset):
        id (None | str | Unset):
        record_id (None | str | Unset):
        storage_id (None | str | Unset):
    """

    delivery_format: ProxyOutputDeliveryFormat
    type_: ProxyOutputType
    format_name: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    record_id: None | str | Unset = UNSET
    storage_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_format = self.delivery_format.value

        type_ = self.type_.value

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

        storage_id: None | str | Unset
        if isinstance(self.storage_id, Unset):
            storage_id = UNSET
        else:
            storage_id = self.storage_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivery_format": delivery_format,
                "type": type_,
            }
        )
        if format_name is not UNSET:
            field_dict["format_name"] = format_name
        if id is not UNSET:
            field_dict["id"] = id
        if record_id is not UNSET:
            field_dict["record_id"] = record_id
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_format = ProxyOutputDeliveryFormat(d.pop("delivery_format"))

        type_ = ProxyOutputType(d.pop("type"))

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

        def _parse_storage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_id = _parse_storage_id(d.pop("storage_id", UNSET))

        proxy_output = cls(
            delivery_format=delivery_format,
            type_=type_,
            format_name=format_name,
            id=id,
            record_id=record_id,
            storage_id=storage_id,
        )

        proxy_output.additional_properties = d
        return proxy_output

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
