from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transcription_profile_type import TranscriptionProfileType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segments_output import SegmentsOutput
    from ..models.timeline_output import TimelineOutput


T = TypeVar("T", bound="TranscriptionProfile")


@_attrs_define
class TranscriptionProfile:
    """
    Attributes:
        outputs (list[SegmentsOutput | TimelineOutput]):
        type_ (TranscriptionProfileType):
        diarization (bool | None | Unset):  Default: True.
        engine (None | str | Unset):  Default: 'whisper'.
        language (None | str | Unset):  Default: 'auto'.
        translate_to (list[str] | None | Unset):
    """

    outputs: list[SegmentsOutput | TimelineOutput]
    type_: TranscriptionProfileType
    diarization: bool | None | Unset = True
    engine: None | str | Unset = "whisper"
    language: None | str | Unset = "auto"
    translate_to: list[str] | None | Unset = UNSET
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

        diarization: bool | None | Unset
        if isinstance(self.diarization, Unset):
            diarization = UNSET
        else:
            diarization = self.diarization

        engine: None | str | Unset
        if isinstance(self.engine, Unset):
            engine = UNSET
        else:
            engine = self.engine

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        translate_to: list[str] | None | Unset
        if isinstance(self.translate_to, Unset):
            translate_to = UNSET
        elif isinstance(self.translate_to, list):
            translate_to = self.translate_to

        else:
            translate_to = self.translate_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outputs": outputs,
                "type": type_,
            }
        )
        if diarization is not UNSET:
            field_dict["diarization"] = diarization
        if engine is not UNSET:
            field_dict["engine"] = engine
        if language is not UNSET:
            field_dict["language"] = language
        if translate_to is not UNSET:
            field_dict["translate_to"] = translate_to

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
                    componentsschemas_transcription_profile_outputs_type_0 = (
                        SegmentsOutput.from_dict(data)
                    )

                    return componentsschemas_transcription_profile_outputs_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_transcription_profile_outputs_type_1 = (
                    TimelineOutput.from_dict(data)
                )

                return componentsschemas_transcription_profile_outputs_type_1

            outputs_item = _parse_outputs_item(outputs_item_data)

            outputs.append(outputs_item)

        type_ = TranscriptionProfileType(d.pop("type"))

        def _parse_diarization(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        diarization = _parse_diarization(d.pop("diarization", UNSET))

        def _parse_engine(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine = _parse_engine(d.pop("engine", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        def _parse_translate_to(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                translate_to_type_0 = cast(list[str], data)

                return translate_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        translate_to = _parse_translate_to(d.pop("translate_to", UNSET))

        transcription_profile = cls(
            outputs=outputs,
            type_=type_,
            diarization=diarization,
            engine=engine,
            language=language,
            translate_to=translate_to,
        )

        transcription_profile.additional_properties = d
        return transcription_profile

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
