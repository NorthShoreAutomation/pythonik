from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema


T = TypeVar("T", bound="DifferentPeopleDecisionSchema")


@_attrs_define
class DifferentPeopleDecisionSchema:
    """
    Attributes:
        other_person_id (UUID):
        finding (CleanupFindingRefSchema | None | Unset):
        note (None | str | Unset):
    """

    other_person_id: UUID
    finding: CleanupFindingRefSchema | None | Unset = UNSET
    note: None | str | Unset = UNSET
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

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "other_person_id": other_person_id,
            }
        )
        if finding is not UNSET:
            field_dict["finding"] = finding
        if note is not UNSET:
            field_dict["note"] = note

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

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        different_people_decision_schema = cls(
            other_person_id=other_person_id,
            finding=finding,
            note=note,
        )

        different_people_decision_schema.additional_properties = d
        return different_people_decision_schema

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
