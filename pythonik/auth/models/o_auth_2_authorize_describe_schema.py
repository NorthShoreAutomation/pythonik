from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.o_auth_2_authorize_client_schema import OAuth2AuthorizeClientSchema
    from ..models.o_auth_2_authorize_system_domain import OAuth2AuthorizeSystemDomain
    from ..models.o_auth_2_authorize_user import OAuth2AuthorizeUser


T = TypeVar("T", bound="OAuth2AuthorizeDescribeSchema")


@_attrs_define
class OAuth2AuthorizeDescribeSchema:
    """
    Attributes:
        client (OAuth2AuthorizeClientSchema):
        redirect_uri (str):
        scopes (list[str]):
        system_domain (OAuth2AuthorizeSystemDomain):
        user (OAuth2AuthorizeUser):
        requires_admin_approval (bool | None | Unset):
        state (None | str | Unset):
    """

    client: OAuth2AuthorizeClientSchema
    redirect_uri: str
    scopes: list[str]
    system_domain: OAuth2AuthorizeSystemDomain
    user: OAuth2AuthorizeUser
    requires_admin_approval: bool | None | Unset = UNSET
    state: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client = self.client.to_dict()

        redirect_uri = self.redirect_uri

        scopes = self.scopes

        system_domain = self.system_domain.to_dict()

        user = self.user.to_dict()

        requires_admin_approval: bool | None | Unset
        if isinstance(self.requires_admin_approval, Unset):
            requires_admin_approval = UNSET
        else:
            requires_admin_approval = self.requires_admin_approval

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client": client,
                "redirect_uri": redirect_uri,
                "scopes": scopes,
                "system_domain": system_domain,
                "user": user,
            }
        )
        if requires_admin_approval is not UNSET:
            field_dict["requires_admin_approval"] = requires_admin_approval
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.o_auth_2_authorize_client_schema import (
            OAuth2AuthorizeClientSchema,
        )
        from ..models.o_auth_2_authorize_system_domain import (
            OAuth2AuthorizeSystemDomain,
        )
        from ..models.o_auth_2_authorize_user import OAuth2AuthorizeUser

        d = dict(src_dict)
        client = OAuth2AuthorizeClientSchema.from_dict(d.pop("client"))

        redirect_uri = d.pop("redirect_uri")

        scopes = cast(list[str], d.pop("scopes"))

        system_domain = OAuth2AuthorizeSystemDomain.from_dict(d.pop("system_domain"))

        user = OAuth2AuthorizeUser.from_dict(d.pop("user"))

        def _parse_requires_admin_approval(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        requires_admin_approval = _parse_requires_admin_approval(
            d.pop("requires_admin_approval", UNSET)
        )

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        o_auth_2_authorize_describe_schema = cls(
            client=client,
            redirect_uri=redirect_uri,
            scopes=scopes,
            system_domain=system_domain,
            user=user,
            requires_admin_approval=requires_admin_approval,
            state=state,
        )

        o_auth_2_authorize_describe_schema.additional_properties = d
        return o_auth_2_authorize_describe_schema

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
