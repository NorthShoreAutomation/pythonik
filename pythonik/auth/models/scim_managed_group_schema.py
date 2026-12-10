from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scim_managed_group_schema_group_type_type_1 import (
    SCIMManagedGroupSchemaGroupTypeType1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SCIMManagedGroupSchema")


@_attrs_define
class SCIMManagedGroupSchema:
    """
    Attributes:
        date_created (datetime.datetime | None | Unset):
        description (None | str | Unset):
        group_type (None | SCIMManagedGroupSchemaGroupTypeType1 | Unset):
        id (None | Unset | UUID):
        name (None | str | Unset):
        scim_created (bool | None | Unset):
    """

    date_created: datetime.datetime | None | Unset = UNSET
    description: None | str | Unset = UNSET
    group_type: None | SCIMManagedGroupSchemaGroupTypeType1 | Unset = UNSET
    id: None | Unset | UUID = UNSET
    name: None | str | Unset = UNSET
    scim_created: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        group_type: None | str | Unset
        if isinstance(self.group_type, Unset):
            group_type = UNSET
        elif isinstance(self.group_type, SCIMManagedGroupSchemaGroupTypeType1):
            group_type = self.group_type.value
        else:
            group_type = self.group_type

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        scim_created: bool | None | Unset
        if isinstance(self.scim_created, Unset):
            scim_created = UNSET
        else:
            scim_created = self.scim_created

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if description is not UNSET:
            field_dict["description"] = description
        if group_type is not UNSET:
            field_dict["group_type"] = group_type
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if scim_created is not UNSET:
            field_dict["scim_created"] = scim_created

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_date_created(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_created_type_0 = datetime.datetime.fromisoformat(data)

                return date_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_created = _parse_date_created(d.pop("date_created", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_group_type(
            data: object,
        ) -> None | SCIMManagedGroupSchemaGroupTypeType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_scim_managed_group_schema_group_type_type_1 = (
                    SCIMManagedGroupSchemaGroupTypeType1(data)
                )

                return componentsschemas_scim_managed_group_schema_group_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SCIMManagedGroupSchemaGroupTypeType1 | Unset, data)

        group_type = _parse_group_type(d.pop("group_type", UNSET))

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_scim_created(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        scim_created = _parse_scim_created(d.pop("scim_created", UNSET))

        scim_managed_group_schema = cls(
            date_created=date_created,
            description=description,
            group_type=group_type,
            id=id,
            name=name,
            scim_created=scim_created,
        )

        scim_managed_group_schema.additional_properties = d
        return scim_managed_group_schema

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
