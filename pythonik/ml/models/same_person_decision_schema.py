from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema


T = TypeVar("T", bound="SamePersonDecisionSchema")


@_attrs_define
class SamePersonDecisionSchema:
    """
    Attributes:
        other_person_id (UUID):
        finding (CleanupFindingRefSchema | None | Unset):
        keep_person_id (None | Unset | UUID):
        note (None | str | Unset):
        override (bool | None | Unset):  Default: False.
    """

    other_person_id: UUID
    finding: CleanupFindingRefSchema | None | Unset = UNSET
    keep_person_id: None | Unset | UUID = UNSET
    note: None | str | Unset = UNSET
    override: bool | None | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema

        other_person_id = str(self.other_person_id)

        finding: dict[str, Any] | None | Unset
        if isinstance(self.finding, Unset):
            finding = UNSET
        elif isinstance(self.finding, CleanupFindingRefSchema):
            finding = self.finding.to_dict()
        else:
            finding = self.finding

        keep_person_id: None | str | Unset
        if isinstance(self.keep_person_id, Unset):
            keep_person_id = UNSET
        elif isinstance(self.keep_person_id, UUID):
            keep_person_id = str(self.keep_person_id)
        else:
            keep_person_id = self.keep_person_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        override: bool | None | Unset
        if isinstance(self.override, Unset):
            override = UNSET
        else:
            override = self.override

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "other_person_id": other_person_id,
            }
        )
        if finding is not UNSET:
            field_dict["finding"] = finding
        if keep_person_id is not UNSET:
            field_dict["keep_person_id"] = keep_person_id
        if note is not UNSET:
            field_dict["note"] = note
        if override is not UNSET:
            field_dict["override"] = override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema

        d = dict(src_dict)
        other_person_id = UUID(d.pop("other_person_id"))

        def _parse_finding(data: object) -> CleanupFindingRefSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_1 = CleanupFindingRefSchema.from_dict(data)

                return finding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanupFindingRefSchema | None | Unset, data)

        finding = _parse_finding(d.pop("finding", UNSET))

        def _parse_keep_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                keep_person_id_type_0 = UUID(data)

                return keep_person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        keep_person_id = _parse_keep_person_id(d.pop("keep_person_id", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_override(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        override = _parse_override(d.pop("override", UNSET))

        same_person_decision_schema = cls(
            other_person_id=other_person_id,
            finding=finding,
            keep_person_id=keep_person_id,
            note=note,
            override=override,
        )

        same_person_decision_schema.additional_properties = d
        return same_person_decision_schema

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
