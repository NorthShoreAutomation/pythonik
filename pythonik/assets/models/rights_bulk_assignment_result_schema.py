from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rights_skipped_object import RightsSkippedObject


T = TypeVar("T", bound="RightsBulkAssignmentResultSchema")


@_attrs_define
class RightsBulkAssignmentResultSchema:
    """
    Attributes:
        object_ids (list[UUID] | None | Unset):
        skipped (list[RightsSkippedObject] | None | Unset):
    """

    object_ids: list[UUID] | None | Unset = UNSET
    skipped: list[RightsSkippedObject] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ids: list[str] | None | Unset
        if isinstance(self.object_ids, Unset):
            object_ids = UNSET
        elif isinstance(self.object_ids, list):
            object_ids = []
            for object_ids_type_0_item_data in self.object_ids:
                object_ids_type_0_item = str(object_ids_type_0_item_data)
                object_ids.append(object_ids_type_0_item)

        else:
            object_ids = self.object_ids

        skipped: list[dict[str, Any]] | None | Unset
        if isinstance(self.skipped, Unset):
            skipped = UNSET
        elif isinstance(self.skipped, list):
            skipped = []
            for skipped_type_0_item_data in self.skipped:
                skipped_type_0_item = skipped_type_0_item_data.to_dict()
                skipped.append(skipped_type_0_item)

        else:
            skipped = self.skipped

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_ids is not UNSET:
            field_dict["object_ids"] = object_ids
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rights_skipped_object import RightsSkippedObject

        d = dict(src_dict)

        def _parse_object_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                object_ids_type_0 = []
                _object_ids_type_0 = data
                for object_ids_type_0_item_data in _object_ids_type_0:
                    object_ids_type_0_item = UUID(object_ids_type_0_item_data)

                    object_ids_type_0.append(object_ids_type_0_item)

                return object_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        object_ids = _parse_object_ids(d.pop("object_ids", UNSET))

        def _parse_skipped(data: object) -> list[RightsSkippedObject] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skipped_type_0 = []
                _skipped_type_0 = data
                for skipped_type_0_item_data in _skipped_type_0:
                    skipped_type_0_item = RightsSkippedObject.from_dict(
                        skipped_type_0_item_data
                    )

                    skipped_type_0.append(skipped_type_0_item)

                return skipped_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RightsSkippedObject] | None | Unset, data)

        skipped = _parse_skipped(d.pop("skipped", UNSET))

        rights_bulk_assignment_result_schema = cls(
            object_ids=object_ids,
            skipped=skipped,
        )

        rights_bulk_assignment_result_schema.additional_properties = d
        return rights_bulk_assignment_result_schema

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
