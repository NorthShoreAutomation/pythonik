from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.semantic_visual_schema_analysis_type_0 import (
        SemanticVisualSchemaAnalysisType0,
    )


T = TypeVar("T", bound="SemanticVisualSchema")


@_attrs_define
class SemanticVisualSchema:
    """
    Attributes:
        analysis (None | SemanticVisualSchemaAnalysisType0 | Unset):
        keyframe_milliseconds (int | None | Unset):
    """

    analysis: None | SemanticVisualSchemaAnalysisType0 | Unset = UNSET
    keyframe_milliseconds: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.semantic_visual_schema_analysis_type_0 import (
            SemanticVisualSchemaAnalysisType0,
        )

        analysis: dict[str, Any] | None | Unset
        if isinstance(self.analysis, Unset):
            analysis = UNSET
        elif isinstance(self.analysis, SemanticVisualSchemaAnalysisType0):
            analysis = self.analysis.to_dict()
        else:
            analysis = self.analysis

        keyframe_milliseconds: int | None | Unset
        if isinstance(self.keyframe_milliseconds, Unset):
            keyframe_milliseconds = UNSET
        else:
            keyframe_milliseconds = self.keyframe_milliseconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if analysis is not UNSET:
            field_dict["analysis"] = analysis
        if keyframe_milliseconds is not UNSET:
            field_dict["keyframe_milliseconds"] = keyframe_milliseconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.semantic_visual_schema_analysis_type_0 import (
            SemanticVisualSchemaAnalysisType0,
        )

        d = dict(src_dict)

        def _parse_analysis(
            data: object,
        ) -> None | SemanticVisualSchemaAnalysisType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                analysis_type_0 = SemanticVisualSchemaAnalysisType0.from_dict(data)

                return analysis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SemanticVisualSchemaAnalysisType0 | Unset, data)

        analysis = _parse_analysis(d.pop("analysis", UNSET))

        def _parse_keyframe_milliseconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        keyframe_milliseconds = _parse_keyframe_milliseconds(
            d.pop("keyframe_milliseconds", UNSET)
        )

        semantic_visual_schema = cls(
            analysis=analysis,
            keyframe_milliseconds=keyframe_milliseconds,
        )

        semantic_visual_schema.additional_properties = d
        return semantic_visual_schema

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
