from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SCIMConfigSchema")


@_attrs_define
class SCIMConfigSchema:
    """
    Attributes:
        adopt_existing_groups (bool | None | Unset):
        app_id (None | Unset | UUID):
        date_created (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        enabled (bool | None | Unset):
        id (None | Unset | UUID):
        identity_provider_id (None | Unset | UUID):
        name (None | str | Unset):
        scim_base_url (None | str | Unset):
        system_domain_id (None | Unset | UUID):
        token_date_created (datetime.datetime | None | Unset):
        token_expires (datetime.datetime | None | Unset):
        token_id (None | Unset | UUID):
    """

    adopt_existing_groups: bool | None | Unset = UNSET
    app_id: None | Unset | UUID = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    enabled: bool | None | Unset = UNSET
    id: None | Unset | UUID = UNSET
    identity_provider_id: None | Unset | UUID = UNSET
    name: None | str | Unset = UNSET
    scim_base_url: None | str | Unset = UNSET
    system_domain_id: None | Unset | UUID = UNSET
    token_date_created: datetime.datetime | None | Unset = UNSET
    token_expires: datetime.datetime | None | Unset = UNSET
    token_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        adopt_existing_groups: bool | None | Unset
        if isinstance(self.adopt_existing_groups, Unset):
            adopt_existing_groups = UNSET
        else:
            adopt_existing_groups = self.adopt_existing_groups

        app_id: None | str | Unset
        if isinstance(self.app_id, Unset):
            app_id = UNSET
        elif isinstance(self.app_id, UUID):
            app_id = str(self.app_id)
        else:
            app_id = self.app_id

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

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        identity_provider_id: None | str | Unset
        if isinstance(self.identity_provider_id, Unset):
            identity_provider_id = UNSET
        elif isinstance(self.identity_provider_id, UUID):
            identity_provider_id = str(self.identity_provider_id)
        else:
            identity_provider_id = self.identity_provider_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        scim_base_url: None | str | Unset
        if isinstance(self.scim_base_url, Unset):
            scim_base_url = UNSET
        else:
            scim_base_url = self.scim_base_url

        system_domain_id: None | str | Unset
        if isinstance(self.system_domain_id, Unset):
            system_domain_id = UNSET
        elif isinstance(self.system_domain_id, UUID):
            system_domain_id = str(self.system_domain_id)
        else:
            system_domain_id = self.system_domain_id

        token_date_created: None | str | Unset
        if isinstance(self.token_date_created, Unset):
            token_date_created = UNSET
        elif isinstance(self.token_date_created, datetime.datetime):
            token_date_created = self.token_date_created.isoformat()
        else:
            token_date_created = self.token_date_created

        token_expires: None | str | Unset
        if isinstance(self.token_expires, Unset):
            token_expires = UNSET
        elif isinstance(self.token_expires, datetime.datetime):
            token_expires = self.token_expires.isoformat()
        else:
            token_expires = self.token_expires

        token_id: None | str | Unset
        if isinstance(self.token_id, Unset):
            token_id = UNSET
        elif isinstance(self.token_id, UUID):
            token_id = str(self.token_id)
        else:
            token_id = self.token_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if adopt_existing_groups is not UNSET:
            field_dict["adopt_existing_groups"] = adopt_existing_groups
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if id is not UNSET:
            field_dict["id"] = id
        if identity_provider_id is not UNSET:
            field_dict["identity_provider_id"] = identity_provider_id
        if name is not UNSET:
            field_dict["name"] = name
        if scim_base_url is not UNSET:
            field_dict["scim_base_url"] = scim_base_url
        if system_domain_id is not UNSET:
            field_dict["system_domain_id"] = system_domain_id
        if token_date_created is not UNSET:
            field_dict["token_date_created"] = token_date_created
        if token_expires is not UNSET:
            field_dict["token_expires"] = token_expires
        if token_id is not UNSET:
            field_dict["token_id"] = token_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_adopt_existing_groups(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        adopt_existing_groups = _parse_adopt_existing_groups(
            d.pop("adopt_existing_groups", UNSET)
        )

        def _parse_app_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_id_type_0 = UUID(data)

                return app_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        app_id = _parse_app_id(d.pop("app_id", UNSET))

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

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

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

        def _parse_identity_provider_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                identity_provider_id_type_0 = UUID(data)

                return identity_provider_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        identity_provider_id = _parse_identity_provider_id(
            d.pop("identity_provider_id", UNSET)
        )

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_scim_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scim_base_url = _parse_scim_base_url(d.pop("scim_base_url", UNSET))

        def _parse_system_domain_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                system_domain_id_type_0 = UUID(data)

                return system_domain_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        system_domain_id = _parse_system_domain_id(d.pop("system_domain_id", UNSET))

        def _parse_token_date_created(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_date_created_type_0 = datetime.datetime.fromisoformat(data)

                return token_date_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        token_date_created = _parse_token_date_created(
            d.pop("token_date_created", UNSET)
        )

        def _parse_token_expires(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_expires_type_0 = datetime.datetime.fromisoformat(data)

                return token_expires_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        token_expires = _parse_token_expires(d.pop("token_expires", UNSET))

        def _parse_token_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_id_type_0 = UUID(data)

                return token_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        token_id = _parse_token_id(d.pop("token_id", UNSET))

        scim_config_schema = cls(
            adopt_existing_groups=adopt_existing_groups,
            app_id=app_id,
            date_created=date_created,
            date_modified=date_modified,
            enabled=enabled,
            id=id,
            identity_provider_id=identity_provider_id,
            name=name,
            scim_base_url=scim_base_url,
            system_domain_id=system_domain_id,
            token_date_created=token_date_created,
            token_expires=token_expires,
            token_id=token_id,
        )

        scim_config_schema.additional_properties = d
        return scim_config_schema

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
