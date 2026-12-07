from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.person_review_decision_schema import PersonReviewDecisionSchema
    from ..models.split_decision_result_schema_face_moves_type_0_item import (
        SplitDecisionResultSchemaFaceMovesType0Item,
    )
    from ..models.split_decision_result_schema_instance_moves_type_0_item import (
        SplitDecisionResultSchemaInstanceMovesType0Item,
    )


T = TypeVar("T", bound="SplitDecisionResultSchema")


@_attrs_define
class SplitDecisionResultSchema:
    """
    Attributes:
        decision (None | PersonReviewDecisionSchema | Unset):
        face_moves (list[SplitDecisionResultSchemaFaceMovesType0Item] | None | Unset):
        face_moves_total (int | None | Unset):
        instance_moves (list[SplitDecisionResultSchemaInstanceMovesType0Item] | None | Unset):
        instance_moves_total (int | None | Unset):
        job_id (None | Unset | UUID):
        new_person_id (None | Unset | UUID):
        status (None | str | Unset):
    """

    decision: None | PersonReviewDecisionSchema | Unset = UNSET
    face_moves: list[SplitDecisionResultSchemaFaceMovesType0Item] | None | Unset = UNSET
    face_moves_total: int | None | Unset = UNSET
    instance_moves: (
        list[SplitDecisionResultSchemaInstanceMovesType0Item] | None | Unset
    ) = UNSET
    instance_moves_total: int | None | Unset = UNSET
    job_id: None | Unset | UUID = UNSET
    new_person_id: None | Unset | UUID = UNSET
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.person_review_decision_schema import PersonReviewDecisionSchema

        decision: dict[str, Any] | None | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, PersonReviewDecisionSchema):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        face_moves: list[dict[str, Any]] | None | Unset
        if isinstance(self.face_moves, Unset):
            face_moves = UNSET
        elif isinstance(self.face_moves, list):
            face_moves = []
            for face_moves_type_0_item_data in self.face_moves:
                face_moves_type_0_item = face_moves_type_0_item_data.to_dict()
                face_moves.append(face_moves_type_0_item)

        else:
            face_moves = self.face_moves

        face_moves_total: int | None | Unset
        if isinstance(self.face_moves_total, Unset):
            face_moves_total = UNSET
        else:
            face_moves_total = self.face_moves_total

        instance_moves: list[dict[str, Any]] | None | Unset
        if isinstance(self.instance_moves, Unset):
            instance_moves = UNSET
        elif isinstance(self.instance_moves, list):
            instance_moves = []
            for instance_moves_type_0_item_data in self.instance_moves:
                instance_moves_type_0_item = instance_moves_type_0_item_data.to_dict()
                instance_moves.append(instance_moves_type_0_item)

        else:
            instance_moves = self.instance_moves

        instance_moves_total: int | None | Unset
        if isinstance(self.instance_moves_total, Unset):
            instance_moves_total = UNSET
        else:
            instance_moves_total = self.instance_moves_total

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        elif isinstance(self.job_id, UUID):
            job_id = str(self.job_id)
        else:
            job_id = self.job_id

        new_person_id: None | str | Unset
        if isinstance(self.new_person_id, Unset):
            new_person_id = UNSET
        elif isinstance(self.new_person_id, UUID):
            new_person_id = str(self.new_person_id)
        else:
            new_person_id = self.new_person_id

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
        if face_moves is not UNSET:
            field_dict["face_moves"] = face_moves
        if face_moves_total is not UNSET:
            field_dict["face_moves_total"] = face_moves_total
        if instance_moves is not UNSET:
            field_dict["instance_moves"] = instance_moves
        if instance_moves_total is not UNSET:
            field_dict["instance_moves_total"] = instance_moves_total
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if new_person_id is not UNSET:
            field_dict["new_person_id"] = new_person_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.person_review_decision_schema import PersonReviewDecisionSchema
        from ..models.split_decision_result_schema_face_moves_type_0_item import (
            SplitDecisionResultSchemaFaceMovesType0Item,
        )
        from ..models.split_decision_result_schema_instance_moves_type_0_item import (
            SplitDecisionResultSchemaInstanceMovesType0Item,
        )

        d = dict(src_dict)

        def _parse_decision(data: object) -> None | PersonReviewDecisionSchema | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_1 = PersonReviewDecisionSchema.from_dict(data)

                return decision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PersonReviewDecisionSchema | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_face_moves(
            data: object,
        ) -> list[SplitDecisionResultSchemaFaceMovesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                face_moves_type_0 = []
                _face_moves_type_0 = data
                for face_moves_type_0_item_data in _face_moves_type_0:
                    face_moves_type_0_item = (
                        SplitDecisionResultSchemaFaceMovesType0Item.from_dict(
                            face_moves_type_0_item_data
                        )
                    )

                    face_moves_type_0.append(face_moves_type_0_item)

                return face_moves_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[SplitDecisionResultSchemaFaceMovesType0Item] | None | Unset, data
            )

        face_moves = _parse_face_moves(d.pop("face_moves", UNSET))

        def _parse_face_moves_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        face_moves_total = _parse_face_moves_total(d.pop("face_moves_total", UNSET))

        def _parse_instance_moves(
            data: object,
        ) -> list[SplitDecisionResultSchemaInstanceMovesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                instance_moves_type_0 = []
                _instance_moves_type_0 = data
                for instance_moves_type_0_item_data in _instance_moves_type_0:
                    instance_moves_type_0_item = (
                        SplitDecisionResultSchemaInstanceMovesType0Item.from_dict(
                            instance_moves_type_0_item_data
                        )
                    )

                    instance_moves_type_0.append(instance_moves_type_0_item)

                return instance_moves_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[SplitDecisionResultSchemaInstanceMovesType0Item] | None | Unset,
                data,
            )

        instance_moves = _parse_instance_moves(d.pop("instance_moves", UNSET))

        def _parse_instance_moves_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instance_moves_total = _parse_instance_moves_total(
            d.pop("instance_moves_total", UNSET)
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

        def _parse_new_person_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                new_person_id_type_0 = UUID(data)

                return new_person_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        new_person_id = _parse_new_person_id(d.pop("new_person_id", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        split_decision_result_schema = cls(
            decision=decision,
            face_moves=face_moves,
            face_moves_total=face_moves_total,
            instance_moves=instance_moves,
            instance_moves_total=instance_moves_total,
            job_id=job_id,
            new_person_id=new_person_id,
            status=status,
        )

        split_decision_result_schema.additional_properties = d
        return split_decision_result_schema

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
