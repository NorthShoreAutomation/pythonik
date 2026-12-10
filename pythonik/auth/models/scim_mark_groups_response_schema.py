from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scim_mark_groups_response_schema_refused_type_0 import (
        SCIMMarkGroupsResponseSchemaRefusedType0,
    )


T = TypeVar("T", bound="SCIMMarkGroupsResponseSchema")


@_attrs_define
class SCIMMarkGroupsResponseSchema:
    """
    Attributes:
        marked (list[UUID] | None | Unset):
        refused (None | SCIMMarkGroupsResponseSchemaRefusedType0 | Unset):
    """

    marked: list[UUID] | None | Unset = UNSET
    refused: None | SCIMMarkGroupsResponseSchemaRefusedType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.scim_mark_groups_response_schema_refused_type_0 import (
            SCIMMarkGroupsResponseSchemaRefusedType0,
        )

        marked: list[str] | None | Unset
        if isinstance(self.marked, Unset):
            marked = UNSET
        elif isinstance(self.marked, list):
            marked = []
            for marked_type_0_item_data in self.marked:
                marked_type_0_item = str(marked_type_0_item_data)
                marked.append(marked_type_0_item)

        else:
            marked = self.marked

        refused: dict[str, Any] | None | Unset
        if isinstance(self.refused, Unset):
            refused = UNSET
        elif isinstance(self.refused, SCIMMarkGroupsResponseSchemaRefusedType0):
            refused = self.refused.to_dict()
        else:
            refused = self.refused

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if marked is not UNSET:
            field_dict["marked"] = marked
        if refused is not UNSET:
            field_dict["refused"] = refused

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scim_mark_groups_response_schema_refused_type_0 import (
            SCIMMarkGroupsResponseSchemaRefusedType0,
        )

        d = dict(src_dict)

        def _parse_marked(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                marked_type_0 = []
                _marked_type_0 = data
                for marked_type_0_item_data in _marked_type_0:
                    marked_type_0_item = UUID(marked_type_0_item_data)

                    marked_type_0.append(marked_type_0_item)

                return marked_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        marked = _parse_marked(d.pop("marked", UNSET))

        def _parse_refused(
            data: object,
        ) -> None | SCIMMarkGroupsResponseSchemaRefusedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refused_type_0 = SCIMMarkGroupsResponseSchemaRefusedType0.from_dict(
                    data
                )

                return refused_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SCIMMarkGroupsResponseSchemaRefusedType0 | Unset, data)

        refused = _parse_refused(d.pop("refused", UNSET))

        scim_mark_groups_response_schema = cls(
            marked=marked,
            refused=refused,
        )

        scim_mark_groups_response_schema.additional_properties = d
        return scim_mark_groups_response_schema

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
