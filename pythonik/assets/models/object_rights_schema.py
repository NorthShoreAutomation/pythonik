from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.object_rights_schema_allowed_actions_type_0_item import (
    ObjectRightsSchemaAllowedActionsType0Item,
)
from ..models.object_rights_schema_next_status import ObjectRightsSchemaNextStatus
from ..models.object_rights_schema_status import ObjectRightsSchemaStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.right import Right


T = TypeVar("T", bound="ObjectRightsSchema")


@_attrs_define
class ObjectRightsSchema:
    """
    Attributes:
        allowed_actions (list[ObjectRightsSchemaAllowedActionsType0Item] | None | Unset):
        date_expires (datetime.datetime | None | Unset):
        date_next_change (datetime.datetime | None | Unset):
        date_status_start (datetime.datetime | None | Unset):
        next_status (None | ObjectRightsSchemaNextStatus | Unset):
        object_id (None | Unset | UUID):
        object_type (None | str | Unset):
        right_id (None | Unset | UUID):
        rights (list[Right] | None | Unset):
        status (None | ObjectRightsSchemaStatus | Unset):
    """

    allowed_actions: list[ObjectRightsSchemaAllowedActionsType0Item] | None | Unset = (
        UNSET
    )
    date_expires: datetime.datetime | None | Unset = UNSET
    date_next_change: datetime.datetime | None | Unset = UNSET
    date_status_start: datetime.datetime | None | Unset = UNSET
    next_status: None | ObjectRightsSchemaNextStatus | Unset = UNSET
    object_id: None | Unset | UUID = UNSET
    object_type: None | str | Unset = UNSET
    right_id: None | Unset | UUID = UNSET
    rights: list[Right] | None | Unset = UNSET
    status: None | ObjectRightsSchemaStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_actions: list[str] | None | Unset
        if isinstance(self.allowed_actions, Unset):
            allowed_actions = UNSET
        elif isinstance(self.allowed_actions, list):
            allowed_actions = []
            for allowed_actions_type_0_item_data in self.allowed_actions:
                allowed_actions_type_0_item = allowed_actions_type_0_item_data.value
                allowed_actions.append(allowed_actions_type_0_item)

        else:
            allowed_actions = self.allowed_actions

        date_expires: None | str | Unset
        if isinstance(self.date_expires, Unset):
            date_expires = UNSET
        elif isinstance(self.date_expires, datetime.datetime):
            date_expires = self.date_expires.isoformat()
        else:
            date_expires = self.date_expires

        date_next_change: None | str | Unset
        if isinstance(self.date_next_change, Unset):
            date_next_change = UNSET
        elif isinstance(self.date_next_change, datetime.datetime):
            date_next_change = self.date_next_change.isoformat()
        else:
            date_next_change = self.date_next_change

        date_status_start: None | str | Unset
        if isinstance(self.date_status_start, Unset):
            date_status_start = UNSET
        elif isinstance(self.date_status_start, datetime.datetime):
            date_status_start = self.date_status_start.isoformat()
        else:
            date_status_start = self.date_status_start

        next_status: None | str | Unset
        if isinstance(self.next_status, Unset):
            next_status = UNSET
        elif isinstance(self.next_status, ObjectRightsSchemaNextStatus):
            next_status = self.next_status.value
        else:
            next_status = self.next_status

        object_id: None | str | Unset
        if isinstance(self.object_id, Unset):
            object_id = UNSET
        elif isinstance(self.object_id, UUID):
            object_id = str(self.object_id)
        else:
            object_id = self.object_id

        object_type: None | str | Unset
        if isinstance(self.object_type, Unset):
            object_type = UNSET
        else:
            object_type = self.object_type

        right_id: None | str | Unset
        if isinstance(self.right_id, Unset):
            right_id = UNSET
        elif isinstance(self.right_id, UUID):
            right_id = str(self.right_id)
        else:
            right_id = self.right_id

        rights: list[dict[str, Any]] | None | Unset
        if isinstance(self.rights, Unset):
            rights = UNSET
        elif isinstance(self.rights, list):
            rights = []
            for rights_type_0_item_data in self.rights:
                rights_type_0_item = rights_type_0_item_data.to_dict()
                rights.append(rights_type_0_item)

        else:
            rights = self.rights

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, ObjectRightsSchemaStatus):
            status = self.status.value
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_actions is not UNSET:
            field_dict["allowed_actions"] = allowed_actions
        if date_expires is not UNSET:
            field_dict["date_expires"] = date_expires
        if date_next_change is not UNSET:
            field_dict["date_next_change"] = date_next_change
        if date_status_start is not UNSET:
            field_dict["date_status_start"] = date_status_start
        if next_status is not UNSET:
            field_dict["next_status"] = next_status
        if object_id is not UNSET:
            field_dict["object_id"] = object_id
        if object_type is not UNSET:
            field_dict["object_type"] = object_type
        if right_id is not UNSET:
            field_dict["right_id"] = right_id
        if rights is not UNSET:
            field_dict["rights"] = rights
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.right import Right

        d = dict(src_dict)

        def _parse_allowed_actions(
            data: object,
        ) -> list[ObjectRightsSchemaAllowedActionsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_actions_type_0 = []
                _allowed_actions_type_0 = data
                for allowed_actions_type_0_item_data in _allowed_actions_type_0:
                    allowed_actions_type_0_item = (
                        ObjectRightsSchemaAllowedActionsType0Item(
                            allowed_actions_type_0_item_data
                        )
                    )

                    allowed_actions_type_0.append(allowed_actions_type_0_item)

                return allowed_actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[ObjectRightsSchemaAllowedActionsType0Item] | None | Unset, data
            )

        allowed_actions = _parse_allowed_actions(d.pop("allowed_actions", UNSET))

        def _parse_date_expires(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_expires_type_0 = datetime.datetime.fromisoformat(data)

                return date_expires_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_expires = _parse_date_expires(d.pop("date_expires", UNSET))

        def _parse_date_next_change(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_next_change_type_0 = datetime.datetime.fromisoformat(data)

                return date_next_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_next_change = _parse_date_next_change(d.pop("date_next_change", UNSET))

        def _parse_date_status_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_status_start_type_0 = datetime.datetime.fromisoformat(data)

                return date_status_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_status_start = _parse_date_status_start(d.pop("date_status_start", UNSET))

        def _parse_next_status(
            data: object,
        ) -> None | ObjectRightsSchemaNextStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_status_type_1 = ObjectRightsSchemaNextStatus(data)

                return next_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ObjectRightsSchemaNextStatus | Unset, data)

        next_status = _parse_next_status(d.pop("next_status", UNSET))

        def _parse_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                object_id_type_0 = UUID(data)

                return object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        object_id = _parse_object_id(d.pop("object_id", UNSET))

        def _parse_object_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_type = _parse_object_type(d.pop("object_type", UNSET))

        def _parse_right_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                right_id_type_0 = UUID(data)

                return right_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        right_id = _parse_right_id(d.pop("right_id", UNSET))

        def _parse_rights(data: object) -> list[Right] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rights_type_0 = []
                _rights_type_0 = data
                for rights_type_0_item_data in _rights_type_0:
                    rights_type_0_item = Right.from_dict(rights_type_0_item_data)

                    rights_type_0.append(rights_type_0_item)

                return rights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Right] | None | Unset, data)

        rights = _parse_rights(d.pop("rights", UNSET))

        def _parse_status(data: object) -> None | ObjectRightsSchemaStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = ObjectRightsSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ObjectRightsSchemaStatus | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        object_rights_schema = cls(
            allowed_actions=allowed_actions,
            date_expires=date_expires,
            date_next_change=date_next_change,
            date_status_start=date_status_start,
            next_status=next_status,
            object_id=object_id,
            object_type=object_type,
            right_id=right_id,
            rights=rights,
            status=status,
        )

        object_rights_schema.additional_properties = d
        return object_rights_schema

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
