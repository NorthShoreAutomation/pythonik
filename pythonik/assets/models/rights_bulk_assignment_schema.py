from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rights_bulk_assignment_schema_action import (
    RightsBulkAssignmentSchemaAction,
)
from ..models.rights_bulk_assignment_schema_object_type import (
    RightsBulkAssignmentSchemaObjectType,
)

T = TypeVar("T", bound="RightsBulkAssignmentSchema")


@_attrs_define
class RightsBulkAssignmentSchema:
    """
    Attributes:
        action (RightsBulkAssignmentSchemaAction):
        object_ids (list[UUID]): At most 500
        object_type (RightsBulkAssignmentSchemaObjectType):
    """

    action: RightsBulkAssignmentSchemaAction
    object_ids: list[UUID]
    object_type: RightsBulkAssignmentSchemaObjectType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        object_ids = []
        for object_ids_item_data in self.object_ids:
            object_ids_item = str(object_ids_item_data)
            object_ids.append(object_ids_item)

        object_type = self.object_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "object_ids": object_ids,
                "object_type": object_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = RightsBulkAssignmentSchemaAction(d.pop("action"))

        object_ids = []
        _object_ids = d.pop("object_ids")
        for object_ids_item_data in _object_ids:
            object_ids_item = UUID(object_ids_item_data)

            object_ids.append(object_ids_item)

        object_type = RightsBulkAssignmentSchemaObjectType(d.pop("object_type"))

        rights_bulk_assignment_schema = cls(
            action=action,
            object_ids=object_ids,
            object_type=object_type,
        )

        rights_bulk_assignment_schema.additional_properties = d
        return rights_bulk_assignment_schema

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
