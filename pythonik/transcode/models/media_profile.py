from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.media_profile_type import MediaProfileType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_output import MediaOutput
    from ..models.media_settings import MediaSettings
    from ..models.proxy_output import ProxyOutput
    from ..models.timeline_output import TimelineOutput


T = TypeVar("T", bound="MediaProfile")


@_attrs_define
class MediaProfile:
    """
    Attributes:
        outputs (list[MediaOutput | ProxyOutput | TimelineOutput]):
        type_ (MediaProfileType):
        settings (MediaSettings | None | Unset):
    """

    outputs: list[MediaOutput | ProxyOutput | TimelineOutput]
    type_: MediaProfileType
    settings: MediaSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.media_output import MediaOutput
        from ..models.media_settings import MediaSettings
        from ..models.proxy_output import ProxyOutput

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item: dict[str, Any]
            if isinstance(outputs_item_data, MediaOutput):
                outputs_item = outputs_item_data.to_dict()
            elif isinstance(outputs_item_data, ProxyOutput):
                outputs_item = outputs_item_data.to_dict()
            else:
                outputs_item = outputs_item_data.to_dict()

            outputs.append(outputs_item)

        type_ = self.type_.value

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, MediaSettings):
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
        from ..models.media_output import MediaOutput
        from ..models.media_settings import MediaSettings
        from ..models.proxy_output import ProxyOutput
        from ..models.timeline_output import TimelineOutput

        d = dict(src_dict)
        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:

            def _parse_outputs_item(
                data: object,
            ) -> MediaOutput | ProxyOutput | TimelineOutput:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_media_profile_outputs_type_0 = (
                        MediaOutput.from_dict(data)
                    )

                    return componentsschemas_media_profile_outputs_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_media_profile_outputs_type_1 = (
                        ProxyOutput.from_dict(data)
                    )

                    return componentsschemas_media_profile_outputs_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_media_profile_outputs_type_2 = (
                    TimelineOutput.from_dict(data)
                )

                return componentsschemas_media_profile_outputs_type_2

            outputs_item = _parse_outputs_item(outputs_item_data)

            outputs.append(outputs_item)

        type_ = MediaProfileType(d.pop("type"))

        def _parse_settings(data: object) -> MediaSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_1 = MediaSettings.from_dict(data)

                return settings_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MediaSettings | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        media_profile = cls(
            outputs=outputs,
            type_=type_,
            settings=settings,
        )

        media_profile.additional_properties = d
        return media_profile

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
