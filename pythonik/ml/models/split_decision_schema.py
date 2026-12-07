from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema


T = TypeVar("T", bound="SplitDecisionSchema")


@_attrs_define
class SplitDecisionSchema:
    """
    Attributes:
        face_ids (list[UUID] | None | Unset):
        finding (CleanupFindingRefSchema | None | Unset):
        group_face_id (None | Unset | UUID):
        new_person_name (None | str | Unset):
        note (None | str | Unset):
    """

    face_ids: list[UUID] | None | Unset = UNSET
    finding: CleanupFindingRefSchema | None | Unset = UNSET
    group_face_id: None | Unset | UUID = UNSET
    new_person_name: None | str | Unset = UNSET
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema

        face_ids: list[str] | None | Unset
        if isinstance(self.face_ids, Unset):
            face_ids = UNSET
        elif isinstance(self.face_ids, list):
            face_ids = []
            for face_ids_type_0_item_data in self.face_ids:
                face_ids_type_0_item = str(face_ids_type_0_item_data)
                face_ids.append(face_ids_type_0_item)

        else:
            face_ids = self.face_ids

        finding: dict[str, Any] | None | Unset
        if isinstance(self.finding, Unset):
            finding = UNSET
        elif isinstance(self.finding, CleanupFindingRefSchema):
            finding = self.finding.to_dict()
        else:
            finding = self.finding

        group_face_id: None | str | Unset
        if isinstance(self.group_face_id, Unset):
            group_face_id = UNSET
        elif isinstance(self.group_face_id, UUID):
            group_face_id = str(self.group_face_id)
        else:
            group_face_id = self.group_face_id

        new_person_name: None | str | Unset
        if isinstance(self.new_person_name, Unset):
            new_person_name = UNSET
        else:
            new_person_name = self.new_person_name

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if face_ids is not UNSET:
            field_dict["face_ids"] = face_ids
        if finding is not UNSET:
            field_dict["finding"] = finding
        if group_face_id is not UNSET:
            field_dict["group_face_id"] = group_face_id
        if new_person_name is not UNSET:
            field_dict["new_person_name"] = new_person_name
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cleanup_finding_ref_schema import CleanupFindingRefSchema

        d = dict(src_dict)

        def _parse_face_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                face_ids_type_0 = []
                _face_ids_type_0 = data
                for face_ids_type_0_item_data in _face_ids_type_0:
                    face_ids_type_0_item = UUID(face_ids_type_0_item_data)

                    face_ids_type_0.append(face_ids_type_0_item)

                return face_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        face_ids = _parse_face_ids(d.pop("face_ids", UNSET))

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

        def _parse_group_face_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                group_face_id_type_0 = UUID(data)

                return group_face_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        group_face_id = _parse_group_face_id(d.pop("group_face_id", UNSET))

        def _parse_new_person_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_person_name = _parse_new_person_name(d.pop("new_person_name", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        split_decision_schema = cls(
            face_ids=face_ids,
            finding=finding,
            group_face_id=group_face_id,
            new_person_name=new_person_name,
            note=note,
        )

        split_decision_schema.additional_properties = d
        return split_decision_schema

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
