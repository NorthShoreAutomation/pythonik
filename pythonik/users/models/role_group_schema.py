from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_group_schema_default_user_type import RoleGroupSchemaDefaultUserType
from ..models.role_group_schema_group_type import RoleGroupSchemaGroupType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_system_metadata_schema import GroupSystemMetadataSchema
    from ..models.role_categories_schema import RoleCategoriesSchema


T = TypeVar("T", bound="RoleGroupSchema")


@_attrs_define
class RoleGroupSchema:
    """
    Attributes:
        name (str):
        alias (None | str | Unset):
        date_created (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        default_user_type (None | RoleGroupSchemaDefaultUserType | Unset):
        description (None | str | Unset):
        external_id (None | str | Unset):
        group_type (None | RoleGroupSchemaGroupType | Unset):
        id (None | Unset | UUID):
        is_legacy_everyone (bool | None | Unset):
        is_saml_group (bool | None | Unset):
        role_categories (None | RoleCategoriesSchema | Unset):
        roles (list[str] | None | Unset):
        saml_primary_group_priority (int | None | Unset):
        system_metadata (GroupSystemMetadataSchema | None | Unset):
    """

    name: str
    alias: None | str | Unset = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    default_user_type: None | RoleGroupSchemaDefaultUserType | Unset = UNSET
    description: None | str | Unset = UNSET
    external_id: None | str | Unset = UNSET
    group_type: None | RoleGroupSchemaGroupType | Unset = UNSET
    id: None | Unset | UUID = UNSET
    is_legacy_everyone: bool | None | Unset = UNSET
    is_saml_group: bool | None | Unset = UNSET
    role_categories: None | RoleCategoriesSchema | Unset = UNSET
    roles: list[str] | None | Unset = UNSET
    saml_primary_group_priority: int | None | Unset = UNSET
    system_metadata: GroupSystemMetadataSchema | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.group_system_metadata_schema import GroupSystemMetadataSchema
        from ..models.role_categories_schema import RoleCategoriesSchema

        name = self.name

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        date_modified: None | str | Unset
        if isinstance(self.date_modified, Unset):
            date_modified = UNSET
        elif isinstance(self.date_modified, datetime.datetime):
            date_modified = self.date_modified.isoformat()
        else:
            date_modified = self.date_modified

        default_user_type: None | str | Unset
        if isinstance(self.default_user_type, Unset):
            default_user_type = UNSET
        elif isinstance(self.default_user_type, RoleGroupSchemaDefaultUserType):
            default_user_type = self.default_user_type.value
        else:
            default_user_type = self.default_user_type

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        group_type: None | str | Unset
        if isinstance(self.group_type, Unset):
            group_type = UNSET
        elif isinstance(self.group_type, RoleGroupSchemaGroupType):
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

        is_legacy_everyone: bool | None | Unset
        if isinstance(self.is_legacy_everyone, Unset):
            is_legacy_everyone = UNSET
        else:
            is_legacy_everyone = self.is_legacy_everyone

        is_saml_group: bool | None | Unset
        if isinstance(self.is_saml_group, Unset):
            is_saml_group = UNSET
        else:
            is_saml_group = self.is_saml_group

        role_categories: dict[str, Any] | None | Unset
        if isinstance(self.role_categories, Unset):
            role_categories = UNSET
        elif isinstance(self.role_categories, RoleCategoriesSchema):
            role_categories = self.role_categories.to_dict()
        else:
            role_categories = self.role_categories

        roles: list[str] | None | Unset
        if isinstance(self.roles, Unset):
            roles = UNSET
        elif isinstance(self.roles, list):
            roles = self.roles

        else:
            roles = self.roles

        saml_primary_group_priority: int | None | Unset
        if isinstance(self.saml_primary_group_priority, Unset):
            saml_primary_group_priority = UNSET
        else:
            saml_primary_group_priority = self.saml_primary_group_priority

        system_metadata: dict[str, Any] | None | Unset
        if isinstance(self.system_metadata, Unset):
            system_metadata = UNSET
        elif isinstance(self.system_metadata, GroupSystemMetadataSchema):
            system_metadata = self.system_metadata.to_dict()
        else:
            system_metadata = self.system_metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if alias is not UNSET:
            field_dict["alias"] = alias
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if default_user_type is not UNSET:
            field_dict["default_user_type"] = default_user_type
        if description is not UNSET:
            field_dict["description"] = description
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if group_type is not UNSET:
            field_dict["group_type"] = group_type
        if id is not UNSET:
            field_dict["id"] = id
        if is_legacy_everyone is not UNSET:
            field_dict["is_legacy_everyone"] = is_legacy_everyone
        if is_saml_group is not UNSET:
            field_dict["is_saml_group"] = is_saml_group
        if role_categories is not UNSET:
            field_dict["role_categories"] = role_categories
        if roles is not UNSET:
            field_dict["roles"] = roles
        if saml_primary_group_priority is not UNSET:
            field_dict["saml_primary_group_priority"] = saml_primary_group_priority
        if system_metadata is not UNSET:
            field_dict["system_metadata"] = system_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_system_metadata_schema import GroupSystemMetadataSchema
        from ..models.role_categories_schema import RoleCategoriesSchema

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))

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

        def _parse_date_modified(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_modified_type_0 = datetime.datetime.fromisoformat(data)

                return date_modified_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_modified = _parse_date_modified(d.pop("date_modified", UNSET))

        def _parse_default_user_type(
            data: object,
        ) -> None | RoleGroupSchemaDefaultUserType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_user_type_type_1 = RoleGroupSchemaDefaultUserType(data)

                return default_user_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RoleGroupSchemaDefaultUserType | Unset, data)

        default_user_type = _parse_default_user_type(d.pop("default_user_type", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("external_id", UNSET))

        def _parse_group_type(data: object) -> None | RoleGroupSchemaGroupType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                group_type_type_1 = RoleGroupSchemaGroupType(data)

                return group_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RoleGroupSchemaGroupType | Unset, data)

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

        def _parse_is_legacy_everyone(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_legacy_everyone = _parse_is_legacy_everyone(
            d.pop("is_legacy_everyone", UNSET)
        )

        def _parse_is_saml_group(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_saml_group = _parse_is_saml_group(d.pop("is_saml_group", UNSET))

        def _parse_role_categories(data: object) -> None | RoleCategoriesSchema | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                role_categories_type_1 = RoleCategoriesSchema.from_dict(data)

                return role_categories_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RoleCategoriesSchema | Unset, data)

        role_categories = _parse_role_categories(d.pop("role_categories", UNSET))

        def _parse_roles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                roles_type_0 = cast(list[str], data)

                return roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        roles = _parse_roles(d.pop("roles", UNSET))

        def _parse_saml_primary_group_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        saml_primary_group_priority = _parse_saml_primary_group_priority(
            d.pop("saml_primary_group_priority", UNSET)
        )

        def _parse_system_metadata(
            data: object,
        ) -> GroupSystemMetadataSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                system_metadata_type_1 = GroupSystemMetadataSchema.from_dict(data)

                return system_metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GroupSystemMetadataSchema | None | Unset, data)

        system_metadata = _parse_system_metadata(d.pop("system_metadata", UNSET))

        role_group_schema = cls(
            name=name,
            alias=alias,
            date_created=date_created,
            date_modified=date_modified,
            default_user_type=default_user_type,
            description=description,
            external_id=external_id,
            group_type=group_type,
            id=id,
            is_legacy_everyone=is_legacy_everyone,
            is_saml_group=is_saml_group,
            role_categories=role_categories,
            roles=roles,
            saml_primary_group_priority=saml_primary_group_priority,
            system_metadata=system_metadata,
        )

        role_group_schema.additional_properties = d
        return role_group_schema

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
