from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.media_understanding_profile_analyses_type_0_item import (
    MediaUnderstandingProfileAnalysesType0Item,
)
from ..models.media_understanding_profile_type import MediaUnderstandingProfileType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segments_output import SegmentsOutput
    from ..models.timeline_output import TimelineOutput


T = TypeVar("T", bound="MediaUnderstandingProfile")


@_attrs_define
class MediaUnderstandingProfile:
    """
    Attributes:
        outputs (list[SegmentsOutput | TimelineOutput]):
        type_ (MediaUnderstandingProfileType):
        analyses (list[MediaUnderstandingProfileAnalysesType0Item] | None | Unset):
    """

    outputs: list[SegmentsOutput | TimelineOutput]
    type_: MediaUnderstandingProfileType
    analyses: list[MediaUnderstandingProfileAnalysesType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.segments_output import SegmentsOutput

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item: dict[str, Any]
            if isinstance(outputs_item_data, SegmentsOutput):
                outputs_item = outputs_item_data.to_dict()
            else:
                outputs_item = outputs_item_data.to_dict()

            outputs.append(outputs_item)

        type_ = self.type_.value

        analyses: list[str] | None | Unset
        if isinstance(self.analyses, Unset):
            analyses = UNSET
        elif isinstance(self.analyses, list):
            analyses = []
            for analyses_type_0_item_data in self.analyses:
                analyses_type_0_item = analyses_type_0_item_data.value
                analyses.append(analyses_type_0_item)

        else:
            analyses = self.analyses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outputs": outputs,
                "type": type_,
            }
        )
        if analyses is not UNSET:
            field_dict["analyses"] = analyses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.segments_output import SegmentsOutput
        from ..models.timeline_output import TimelineOutput

        d = dict(src_dict)
        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:

            def _parse_outputs_item(data: object) -> SegmentsOutput | TimelineOutput:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_media_understanding_profile_outputs_type_0 = (
                        SegmentsOutput.from_dict(data)
                    )

                    return componentsschemas_media_understanding_profile_outputs_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_media_understanding_profile_outputs_type_1 = (
                    TimelineOutput.from_dict(data)
                )

                return componentsschemas_media_understanding_profile_outputs_type_1

            outputs_item = _parse_outputs_item(outputs_item_data)

            outputs.append(outputs_item)

        type_ = MediaUnderstandingProfileType(d.pop("type"))

        def _parse_analyses(
            data: object,
        ) -> list[MediaUnderstandingProfileAnalysesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                analyses_type_0 = []
                _analyses_type_0 = data
                for analyses_type_0_item_data in _analyses_type_0:
                    analyses_type_0_item = MediaUnderstandingProfileAnalysesType0Item(
                        analyses_type_0_item_data
                    )

                    analyses_type_0.append(analyses_type_0_item)

                return analyses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[MediaUnderstandingProfileAnalysesType0Item] | None | Unset, data
            )

        analyses = _parse_analyses(d.pop("analyses", UNSET))

        media_understanding_profile = cls(
            outputs=outputs,
            type_=type_,
            analyses=analyses,
        )

        media_understanding_profile.additional_properties = d
        return media_understanding_profile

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
