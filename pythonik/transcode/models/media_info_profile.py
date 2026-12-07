from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.media_info_profile_type import MediaInfoProfileType

if TYPE_CHECKING:
    from ..models.source_format_output import SourceFormatOutput


T = TypeVar("T", bound="MediaInfoProfile")


@_attrs_define
class MediaInfoProfile:
    """
    Attributes:
        outputs (list[SourceFormatOutput]):
        type_ (MediaInfoProfileType):
    """

    outputs: list[SourceFormatOutput]
    type_: MediaInfoProfileType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outputs": outputs,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_format_output import SourceFormatOutput

        d = dict(src_dict)
        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = SourceFormatOutput.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        type_ = MediaInfoProfileType(d.pop("type"))

        media_info_profile = cls(
            outputs=outputs,
            type_=type_,
        )

        media_info_profile.additional_properties = d
        return media_info_profile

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
