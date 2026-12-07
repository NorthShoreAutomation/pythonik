from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.edit_proxy_profile_type import EditProxyProfileType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edit_proxy_output import EditProxyOutput
    from ..models.edit_proxy_settings import EditProxySettings


T = TypeVar("T", bound="EditProxyProfile")


@_attrs_define
class EditProxyProfile:
    """
    Attributes:
        outputs (list[EditProxyOutput]):
        type_ (EditProxyProfileType):
        settings (EditProxySettings | None | Unset):
    """

    outputs: list[EditProxyOutput]
    type_: EditProxyProfileType
    settings: EditProxySettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.edit_proxy_settings import EditProxySettings

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        type_ = self.type_.value

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, EditProxySettings):
            settings = self.settings.to_dict()
        else:
            settings = self.settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outputs": outputs,
                "type": type_,
            }
        )
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.edit_proxy_output import EditProxyOutput
        from ..models.edit_proxy_settings import EditProxySettings

        d = dict(src_dict)
        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = EditProxyOutput.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        type_ = EditProxyProfileType(d.pop("type"))

        def _parse_settings(data: object) -> EditProxySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_1 = EditProxySettings.from_dict(data)

                return settings_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EditProxySettings | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        edit_proxy_profile = cls(
            outputs=outputs,
            type_=type_,
            settings=settings,
        )

        edit_proxy_profile.additional_properties = d
        return edit_proxy_profile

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
