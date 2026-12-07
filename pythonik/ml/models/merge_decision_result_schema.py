from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.person_review_decision import PersonReviewDecision


T = TypeVar("T", bound="MergeDecisionResultSchema")


@_attrs_define
class MergeDecisionResultSchema:
    """
    Attributes:
        decision (None | PersonReviewDecision | Unset):
        destination_person_id (None | Unset | UUID):
        job_id (None | Unset | UUID):
        source_person_id (None | Unset | UUID):
        status (None | str | Unset):
    """

    decision: None | PersonReviewDecision | Unset = UNSET
    destination_person_id: None | Unset | UUID = UNSET
    job_id: None | Unset | UUID = UNSET
    source_person_id: None | Unset | UUID = UNSET
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.person_review_decision import PersonReviewDecision

        decision: dict[str, Any] | None | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, PersonReviewDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        destination_person_id: None | str | Unset
        if isinstance(self.destination_person_id, Unset):
            destination_person_id = UNSET
        elif isinstance(self.destination_person_id, UUID):
            destination_person_id = str(self.destination_person_id)
        else:
            destination_person_id = self.destination_person_id

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        elif isinstance(self.job_id, UUID):
            job_id = str(self.job_id)
        else:
            job_id = self.job_id

        source_person_id: None | str | Unset
        if isinstance(self.source_person_id, Unset):
            source_person_id = UNSET
        elif isinstance(self.source_person_id, UUID):
            source_person_id = str(self.source_person_id)
        else:
            source_person_id = self.source_person_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decision is not UNSET:
            field_dict["decision"] = decision
        if destination_person_id is not UNSET:
            field_dict["destination_person_id"] = destination_person_id
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if source_person_id is not UNSET:
            field_dict["source_person_id"] = source_person_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.person_review_decision import PersonReviewDecision

        d = dict(src_dict)

        def _parse_decision(data: object) -> None | PersonReviewDecision | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_1 = PersonReviewDecision.from_dict(data)

                return decision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PersonReviewDecision | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_destination_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                destination_person_id_type_0 = UUID(data)

                return destination_person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        destination_person_id = _parse_destination_person_id(
            d.pop("destination_person_id", UNSET)
        )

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

        def _parse_source_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_person_id_type_0 = UUID(data)

                return source_person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_person_id = _parse_source_person_id(d.pop("source_person_id", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        merge_decision_result_schema = cls(
            decision=decision,
            destination_person_id=destination_person_id,
            job_id=job_id,
            source_person_id=source_person_id,
            status=status,
        )

        merge_decision_result_schema.additional_properties = d
        return merge_decision_result_schema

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
