from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.o_auth_client_registration_schema_grant_types_type_0_item import (
    OAuthClientRegistrationSchemaGrantTypesType0Item,
)
from ..models.o_auth_client_registration_schema_response_types_type_0_item import (
    OAuthClientRegistrationSchemaResponseTypesType0Item,
)
from ..models.o_auth_client_registration_schema_token_endpoint_auth_method import (
    OAuthClientRegistrationSchemaTokenEndpointAuthMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OAuthClientRegistrationSchema")


@_attrs_define
class OAuthClientRegistrationSchema:
    """
    Attributes:
        redirect_uris (list[str]):
        client_name (None | str | Unset):
        client_uri (None | str | Unset):
        grant_types (list[OAuthClientRegistrationSchemaGrantTypesType0Item] | None | Unset):
        response_types (list[OAuthClientRegistrationSchemaResponseTypesType0Item] | None | Unset):
        token_endpoint_auth_method (None | OAuthClientRegistrationSchemaTokenEndpointAuthMethod | Unset):
    """

    redirect_uris: list[str]
    client_name: None | str | Unset = UNSET
    client_uri: None | str | Unset = UNSET
    grant_types: (
        list[OAuthClientRegistrationSchemaGrantTypesType0Item] | None | Unset
    ) = UNSET
    response_types: (
        list[OAuthClientRegistrationSchemaResponseTypesType0Item] | None | Unset
    ) = UNSET
    token_endpoint_auth_method: (
        None | OAuthClientRegistrationSchemaTokenEndpointAuthMethod | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        redirect_uris = self.redirect_uris

        client_name: None | str | Unset
        if isinstance(self.client_name, Unset):
            client_name = UNSET
        else:
            client_name = self.client_name

        client_uri: None | str | Unset
        if isinstance(self.client_uri, Unset):
            client_uri = UNSET
        else:
            client_uri = self.client_uri

        grant_types: list[str] | None | Unset
        if isinstance(self.grant_types, Unset):
            grant_types = UNSET
        elif isinstance(self.grant_types, list):
            grant_types = []
            for grant_types_type_0_item_data in self.grant_types:
                grant_types_type_0_item = grant_types_type_0_item_data.value
                grant_types.append(grant_types_type_0_item)

        else:
            grant_types = self.grant_types

        response_types: list[str] | None | Unset
        if isinstance(self.response_types, Unset):
            response_types = UNSET
        elif isinstance(self.response_types, list):
            response_types = []
            for response_types_type_0_item_data in self.response_types:
                response_types_type_0_item = response_types_type_0_item_data.value
                response_types.append(response_types_type_0_item)

        else:
            response_types = self.response_types

        token_endpoint_auth_method: None | str | Unset
        if isinstance(self.token_endpoint_auth_method, Unset):
            token_endpoint_auth_method = UNSET
        elif isinstance(
            self.token_endpoint_auth_method,
            OAuthClientRegistrationSchemaTokenEndpointAuthMethod,
        ):
            token_endpoint_auth_method = self.token_endpoint_auth_method.value
        else:
            token_endpoint_auth_method = self.token_endpoint_auth_method

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "redirect_uris": redirect_uris,
            }
        )
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if client_uri is not UNSET:
            field_dict["client_uri"] = client_uri
        if grant_types is not UNSET:
            field_dict["grant_types"] = grant_types
        if response_types is not UNSET:
            field_dict["response_types"] = response_types
        if token_endpoint_auth_method is not UNSET:
            field_dict["token_endpoint_auth_method"] = token_endpoint_auth_method

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        redirect_uris = cast(list[str], d.pop("redirect_uris"))

        def _parse_client_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_name = _parse_client_name(d.pop("client_name", UNSET))

        def _parse_client_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_uri = _parse_client_uri(d.pop("client_uri", UNSET))

        def _parse_grant_types(
            data: object,
        ) -> list[OAuthClientRegistrationSchemaGrantTypesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                grant_types_type_0 = []
                _grant_types_type_0 = data
                for grant_types_type_0_item_data in _grant_types_type_0:
                    grant_types_type_0_item = (
                        OAuthClientRegistrationSchemaGrantTypesType0Item(
                            grant_types_type_0_item_data
                        )
                    )

                    grant_types_type_0.append(grant_types_type_0_item)

                return grant_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[OAuthClientRegistrationSchemaGrantTypesType0Item] | None | Unset,
                data,
            )

        grant_types = _parse_grant_types(d.pop("grant_types", UNSET))

        def _parse_response_types(
            data: object,
        ) -> list[OAuthClientRegistrationSchemaResponseTypesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                response_types_type_0 = []
                _response_types_type_0 = data
                for response_types_type_0_item_data in _response_types_type_0:
                    response_types_type_0_item = (
                        OAuthClientRegistrationSchemaResponseTypesType0Item(
                            response_types_type_0_item_data
                        )
                    )

                    response_types_type_0.append(response_types_type_0_item)

                return response_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[OAuthClientRegistrationSchemaResponseTypesType0Item]
                | None
                | Unset,
                data,
            )

        response_types = _parse_response_types(d.pop("response_types", UNSET))

        def _parse_token_endpoint_auth_method(
            data: object,
        ) -> None | OAuthClientRegistrationSchemaTokenEndpointAuthMethod | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_endpoint_auth_method_type_1 = (
                    OAuthClientRegistrationSchemaTokenEndpointAuthMethod(data)
                )

                return token_endpoint_auth_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | OAuthClientRegistrationSchemaTokenEndpointAuthMethod | Unset,
                data,
            )

        token_endpoint_auth_method = _parse_token_endpoint_auth_method(
            d.pop("token_endpoint_auth_method", UNSET)
        )

        o_auth_client_registration_schema = cls(
            redirect_uris=redirect_uris,
            client_name=client_name,
            client_uri=client_uri,
            grant_types=grant_types,
            response_types=response_types,
            token_endpoint_auth_method=token_endpoint_auth_method,
        )

        o_auth_client_registration_schema.additional_properties = d
        return o_auth_client_registration_schema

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
