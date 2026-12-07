from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_input_type import FileInputType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subclip import Subclip


T = TypeVar("T", bound="FileInput")


@_attrs_define
class FileInput:
    """
    Attributes:
        asset_id (str):
        file_id (str):
        file_set_id (str):
        format_id (str):
        type_ (FileInputType):
        version_id (str):
        source_asset_id (None | str | Unset):
        subclip (None | Subclip | Unset):
    """

    asset_id: str
    file_id: str
    file_set_id: str
    format_id: str
    type_: FileInputType
    version_id: str
    source_asset_id: None | str | Unset = UNSET
    subclip: None | Subclip | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.subclip import Subclip

        asset_id = self.asset_id

        file_id = self.file_id

        file_set_id = self.file_set_id

        format_id = self.format_id

        type_ = self.type_.value

        version_id = self.version_id

        source_asset_id: None | str | Unset
        if isinstance(self.source_asset_id, Unset):
            source_asset_id = UNSET
        else:
            source_asset_id = self.source_asset_id

        subclip: dict[str, Any] | None | Unset
        if isinstance(self.subclip, Unset):
            subclip = UNSET
        elif isinstance(self.subclip, Subclip):
            subclip = self.subclip.to_dict()
        else:
            subclip = self.subclip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asset_id": asset_id,
                "file_id": file_id,
                "file_set_id": file_set_id,
                "format_id": format_id,
                "type": type_,
                "version_id": version_id,
            }
        )
        if source_asset_id is not UNSET:
            field_dict["source_asset_id"] = source_asset_id
        if subclip is not UNSET:
            field_dict["subclip"] = subclip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.subclip import Subclip

        d = dict(src_dict)
        asset_id = d.pop("asset_id")

        file_id = d.pop("file_id")

        file_set_id = d.pop("file_set_id")

        format_id = d.pop("format_id")

        type_ = FileInputType(d.pop("type"))

        version_id = d.pop("version_id")

        def _parse_source_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_asset_id = _parse_source_asset_id(d.pop("source_asset_id", UNSET))

        def _parse_subclip(data: object) -> None | Subclip | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subclip_type_1 = Subclip.from_dict(data)

                return subclip_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Subclip | Unset, data)

        subclip = _parse_subclip(d.pop("subclip", UNSET))

        file_input = cls(
            asset_id=asset_id,
            file_id=file_id,
            file_set_id=file_set_id,
            format_id=format_id,
            type_=type_,
            version_id=version_id,
            source_asset_id=source_asset_id,
            subclip=subclip,
        )

        file_input.additional_properties = d
        return file_input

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
