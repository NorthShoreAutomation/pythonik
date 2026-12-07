from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OAuthClientRegistrationResponseSchema")


@_attrs_define
class OAuthClientRegistrationResponseSchema:
    """
    Attributes:
        client_id (str):
        client_id_issued_at (int):
        grant_types (list[str]):
        redirect_uris (list[str]):
        response_types (list[str]):
        token_endpoint_auth_method (str):
        client_name (None | str | Unset):
        client_uri (None | str | Unset):
    """

    client_id: str
    client_id_issued_at: int
    grant_types: list[str]
    redirect_uris: list[str]
    response_types: list[str]
    token_endpoint_auth_method: str
    client_name: None | str | Unset = UNSET
    client_uri: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        client_id_issued_at = self.client_id_issued_at

        grant_types = self.grant_types

        redirect_uris = self.redirect_uris

        response_types = self.response_types

        token_endpoint_auth_method = self.token_endpoint_auth_method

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_id": client_id,
                "client_id_issued_at": client_id_issued_at,
                "grant_types": grant_types,
                "redirect_uris": redirect_uris,
                "response_types": response_types,
                "token_endpoint_auth_method": token_endpoint_auth_method,
            }
        )
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if client_uri is not UNSET:
            field_dict["client_uri"] = client_uri

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        client_id_issued_at = d.pop("client_id_issued_at")

        grant_types = cast(list[str], d.pop("grant_types"))

        redirect_uris = cast(list[str], d.pop("redirect_uris"))

        response_types = cast(list[str], d.pop("response_types"))

        token_endpoint_auth_method = d.pop("token_endpoint_auth_method")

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

        o_auth_client_registration_response_schema = cls(
            client_id=client_id,
            client_id_issued_at=client_id_issued_at,
            grant_types=grant_types,
            redirect_uris=redirect_uris,
            response_types=response_types,
            token_endpoint_auth_method=token_endpoint_auth_method,
            client_name=client_name,
            client_uri=client_uri,
        )

        o_auth_client_registration_response_schema.additional_properties = d
        return o_auth_client_registration_response_schema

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
