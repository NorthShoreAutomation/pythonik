from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PersonReviewDecisionSchema")


@_attrs_define
class PersonReviewDecisionSchema:
    """
    Attributes:
        decided_at (datetime.datetime | None | Unset):
        decided_by (None | Unset | UUID):
        decision (None | str | Unset):
        face_ids (list[UUID] | None | Unset):
        finding_id (None | Unset | UUID):
        finding_kind (None | str | Unset):
        job_id (None | Unset | UUID):
        note (None | str | Unset):
        other_person_id (None | Unset | UUID):
        other_person_name (None | str | Unset):
        person_id (None | Unset | UUID):
        run_id (None | Unset | UUID):
        source (None | str | Unset):
    """

    decided_at: datetime.datetime | None | Unset = UNSET
    decided_by: None | Unset | UUID = UNSET
    decision: None | str | Unset = UNSET
    face_ids: list[UUID] | None | Unset = UNSET
    finding_id: None | Unset | UUID = UNSET
    finding_kind: None | str | Unset = UNSET
    job_id: None | Unset | UUID = UNSET
    note: None | str | Unset = UNSET
    other_person_id: None | Unset | UUID = UNSET
    other_person_name: None | str | Unset = UNSET
    person_id: None | Unset | UUID = UNSET
    run_id: None | Unset | UUID = UNSET
    source: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        decided_by: None | str | Unset
        if isinstance(self.decided_by, Unset):
            decided_by = UNSET
        elif isinstance(self.decided_by, UUID):
            decided_by = str(self.decided_by)
        else:
            decided_by = self.decided_by

        decision: None | str | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        else:
            decision = self.decision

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

        finding_id: None | str | Unset
        if isinstance(self.finding_id, Unset):
            finding_id = UNSET
        elif isinstance(self.finding_id, UUID):
            finding_id = str(self.finding_id)
        else:
            finding_id = self.finding_id

        finding_kind: None | str | Unset
        if isinstance(self.finding_kind, Unset):
            finding_kind = UNSET
        else:
            finding_kind = self.finding_kind

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        elif isinstance(self.job_id, UUID):
            job_id = str(self.job_id)
        else:
            job_id = self.job_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        other_person_id: None | str | Unset
        if isinstance(self.other_person_id, Unset):
            other_person_id = UNSET
        elif isinstance(self.other_person_id, UUID):
            other_person_id = str(self.other_person_id)
        else:
            other_person_id = self.other_person_id

        other_person_name: None | str | Unset
        if isinstance(self.other_person_name, Unset):
            other_person_name = UNSET
        else:
            other_person_name = self.other_person_name

        person_id: None | str | Unset
        if isinstance(self.person_id, Unset):
            person_id = UNSET
        elif isinstance(self.person_id, UUID):
            person_id = str(self.person_id)
        else:
            person_id = self.person_id

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        elif isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by
        if decision is not UNSET:
            field_dict["decision"] = decision
        if face_ids is not UNSET:
            field_dict["face_ids"] = face_ids
        if finding_id is not UNSET:
            field_dict["finding_id"] = finding_id
        if finding_kind is not UNSET:
            field_dict["finding_kind"] = finding_kind
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if note is not UNSET:
            field_dict["note"] = note
        if other_person_id is not UNSET:
            field_dict["other_person_id"] = other_person_id
        if other_person_name is not UNSET:
            field_dict["other_person_name"] = other_person_name
        if person_id is not UNSET:
            field_dict["person_id"] = person_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decided_at", UNSET))

        def _parse_decided_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_by_type_0 = UUID(data)

                return decided_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        decided_by = _parse_decided_by(d.pop("decided_by", UNSET))

        def _parse_decision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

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

        def _parse_finding_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finding_id_type_0 = UUID(data)

                return finding_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        finding_id = _parse_finding_id(d.pop("finding_id", UNSET))

        def _parse_finding_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding_kind = _parse_finding_kind(d.pop("finding_kind", UNSET))

        def _parse_job_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_id_type_0 = UUID(data)

                return job_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        job_id = _parse_job_id(d.pop("job_id", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_other_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                other_person_id_type_0 = UUID(data)

                return other_person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        other_person_id = _parse_other_person_id(d.pop("other_person_id", UNSET))

        def _parse_other_person_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_person_name = _parse_other_person_name(d.pop("other_person_name", UNSET))

        def _parse_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                person_id_type_0 = UUID(data)

                return person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        person_id = _parse_person_id(d.pop("person_id", UNSET))

        def _parse_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                run_id_type_0 = UUID(data)

                return run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        run_id = _parse_run_id(d.pop("run_id", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        person_review_decision_schema = cls(
            decided_at=decided_at,
            decided_by=decided_by,
            decision=decision,
            face_ids=face_ids,
            finding_id=finding_id,
            finding_kind=finding_kind,
            job_id=job_id,
            note=note,
            other_person_id=other_person_id,
            other_person_name=other_person_name,
            person_id=person_id,
            run_id=run_id,
            source=source,
        )

        person_review_decision_schema.additional_properties = d
        return person_review_decision_schema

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
