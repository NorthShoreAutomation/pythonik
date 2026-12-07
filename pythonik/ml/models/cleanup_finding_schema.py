from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cleanup_finding_schema_decision_type_0 import (
        CleanupFindingSchemaDecisionType0,
    )
    from ..models.cleanup_finding_schema_evidence_type_0 import (
        CleanupFindingSchemaEvidenceType0,
    )


T = TypeVar("T", bound="CleanupFindingSchema")


@_attrs_define
class CleanupFindingSchema:
    """
    Attributes:
        action (None | str | Unset):
        applied_at (datetime.datetime | None | Unset):
        asset_id (None | Unset | UUID):
        decided_at (datetime.datetime | None | Unset):
        decided_by (None | Unset | UUID):
        decision (CleanupFindingSchemaDecisionType0 | None | Unset):
        decision_job_id (None | Unset | UUID):
        distance (float | None | Unset):
        evidence (CleanupFindingSchemaEvidenceType0 | None | Unset):
        face_ids (list[UUID] | None | Unset):
        id (None | Unset | UUID):
        kind (None | str | Unset):
        other_person_id (None | Unset | UUID):
        other_person_name (None | str | Unset):
        person_id (None | Unset | UUID):
        person_name (None | str | Unset):
        resolved (bool | None | Unset):
        role (None | str | Unset):
        run_id (None | Unset | UUID):
        version_id (None | Unset | UUID):
    """

    action: None | str | Unset = UNSET
    applied_at: datetime.datetime | None | Unset = UNSET
    asset_id: None | Unset | UUID = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    decided_by: None | Unset | UUID = UNSET
    decision: CleanupFindingSchemaDecisionType0 | None | Unset = UNSET
    decision_job_id: None | Unset | UUID = UNSET
    distance: float | None | Unset = UNSET
    evidence: CleanupFindingSchemaEvidenceType0 | None | Unset = UNSET
    face_ids: list[UUID] | None | Unset = UNSET
    id: None | Unset | UUID = UNSET
    kind: None | str | Unset = UNSET
    other_person_id: None | Unset | UUID = UNSET
    other_person_name: None | str | Unset = UNSET
    person_id: None | Unset | UUID = UNSET
    person_name: None | str | Unset = UNSET
    resolved: bool | None | Unset = UNSET
    role: None | str | Unset = UNSET
    run_id: None | Unset | UUID = UNSET
    version_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cleanup_finding_schema_decision_type_0 import (
            CleanupFindingSchemaDecisionType0,
        )
        from ..models.cleanup_finding_schema_evidence_type_0 import (
            CleanupFindingSchemaEvidenceType0,
        )

        action: None | str | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        else:
            action = self.action

        applied_at: None | str | Unset
        if isinstance(self.applied_at, Unset):
            applied_at = UNSET
        elif isinstance(self.applied_at, datetime.datetime):
            applied_at = self.applied_at.isoformat()
        else:
            applied_at = self.applied_at

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        elif isinstance(self.asset_id, UUID):
            asset_id = str(self.asset_id)
        else:
            asset_id = self.asset_id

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

        decision: dict[str, Any] | None | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, CleanupFindingSchemaDecisionType0):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        decision_job_id: None | str | Unset
        if isinstance(self.decision_job_id, Unset):
            decision_job_id = UNSET
        elif isinstance(self.decision_job_id, UUID):
            decision_job_id = str(self.decision_job_id)
        else:
            decision_job_id = self.decision_job_id

        distance: float | None | Unset
        if isinstance(self.distance, Unset):
            distance = UNSET
        else:
            distance = self.distance

        evidence: dict[str, Any] | None | Unset
        if isinstance(self.evidence, Unset):
            evidence = UNSET
        elif isinstance(self.evidence, CleanupFindingSchemaEvidenceType0):
            evidence = self.evidence.to_dict()
        else:
            evidence = self.evidence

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

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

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

        person_name: None | str | Unset
        if isinstance(self.person_name, Unset):
            person_name = UNSET
        else:
            person_name = self.person_name

        resolved: bool | None | Unset
        if isinstance(self.resolved, Unset):
            resolved = UNSET
        else:
            resolved = self.resolved

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        elif isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        elif isinstance(self.version_id, UUID):
            version_id = str(self.version_id)
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if applied_at is not UNSET:
            field_dict["applied_at"] = applied_at
        if asset_id is not UNSET:
            field_dict["asset_id"] = asset_id
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by
        if decision is not UNSET:
            field_dict["decision"] = decision
        if decision_job_id is not UNSET:
            field_dict["decision_job_id"] = decision_job_id
        if distance is not UNSET:
            field_dict["distance"] = distance
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if face_ids is not UNSET:
            field_dict["face_ids"] = face_ids
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if other_person_id is not UNSET:
            field_dict["other_person_id"] = other_person_id
        if other_person_name is not UNSET:
            field_dict["other_person_name"] = other_person_name
        if person_id is not UNSET:
            field_dict["person_id"] = person_id
        if person_name is not UNSET:
            field_dict["person_name"] = person_name
        if resolved is not UNSET:
            field_dict["resolved"] = resolved
        if role is not UNSET:
            field_dict["role"] = role
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cleanup_finding_schema_decision_type_0 import (
            CleanupFindingSchemaDecisionType0,
        )
        from ..models.cleanup_finding_schema_evidence_type_0 import (
            CleanupFindingSchemaEvidenceType0,
        )

        d = dict(src_dict)

        def _parse_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action = _parse_action(d.pop("action", UNSET))

        def _parse_applied_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applied_at_type_0 = datetime.datetime.fromisoformat(data)

                return applied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        applied_at = _parse_applied_at(d.pop("applied_at", UNSET))

        def _parse_asset_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                asset_id_type_0 = UUID(data)

                return asset_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        asset_id = _parse_asset_id(d.pop("asset_id", UNSET))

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

        def _parse_decision(
            data: object,
        ) -> CleanupFindingSchemaDecisionType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_0 = CleanupFindingSchemaDecisionType0.from_dict(data)

                return decision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanupFindingSchemaDecisionType0 | None | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_decision_job_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_job_id_type_0 = UUID(data)

                return decision_job_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        decision_job_id = _parse_decision_job_id(d.pop("decision_job_id", UNSET))

        def _parse_distance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        distance = _parse_distance(d.pop("distance", UNSET))

        def _parse_evidence(
            data: object,
        ) -> CleanupFindingSchemaEvidenceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                evidence_type_0 = CleanupFindingSchemaEvidenceType0.from_dict(data)

                return evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanupFindingSchemaEvidenceType0 | None | Unset, data)

        evidence = _parse_evidence(d.pop("evidence", UNSET))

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

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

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

        def _parse_person_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        person_name = _parse_person_name(d.pop("person_name", UNSET))

        def _parse_resolved(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        resolved = _parse_resolved(d.pop("resolved", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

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

        def _parse_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                version_id_type_0 = UUID(data)

                return version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        version_id = _parse_version_id(d.pop("version_id", UNSET))

        cleanup_finding_schema = cls(
            action=action,
            applied_at=applied_at,
            asset_id=asset_id,
            decided_at=decided_at,
            decided_by=decided_by,
            decision=decision,
            decision_job_id=decision_job_id,
            distance=distance,
            evidence=evidence,
            face_ids=face_ids,
            id=id,
            kind=kind,
            other_person_id=other_person_id,
            other_person_name=other_person_name,
            person_id=person_id,
            person_name=person_name,
            resolved=resolved,
            role=role,
            run_id=run_id,
            version_id=version_id,
        )

        cleanup_finding_schema.additional_properties = d
        return cleanup_finding_schema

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
