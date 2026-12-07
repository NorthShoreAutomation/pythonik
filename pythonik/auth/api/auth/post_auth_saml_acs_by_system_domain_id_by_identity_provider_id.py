from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_auth_saml_acs_by_system_domain_id_by_identity_provider_id_response_default import (
    PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    system_domain_id: str,
    identity_provider_id: str,
    *,
    app_name: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app-name"] = app_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/auth/saml/acs/{system_domain_id}/{identity_provider_id}/".format(
            system_domain_id=quote(str(system_domain_id), safe=""),
            identity_provider_id=quote(str(identity_provider_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault:
    if response.status_code == 302:
        response_302 = cast(Any, None)
        return response_302

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    system_domain_id: str,
    identity_provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    app_name: str | Unset = UNSET,
) -> Response[Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault]:
    """SAML Assertion Consumer Service

    Args:
        system_domain_id (str):
        identity_provider_id (str):
        app_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault]
    """

    kwargs = _get_kwargs(
        system_domain_id=system_domain_id,
        identity_provider_id=identity_provider_id,
        app_name=app_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    system_domain_id: str,
    identity_provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    app_name: str | Unset = UNSET,
) -> Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault | None:
    """SAML Assertion Consumer Service

    Args:
        system_domain_id (str):
        identity_provider_id (str):
        app_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault
    """

    return sync_detailed(
        system_domain_id=system_domain_id,
        identity_provider_id=identity_provider_id,
        client=client,
        app_name=app_name,
    ).parsed


async def asyncio_detailed(
    system_domain_id: str,
    identity_provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    app_name: str | Unset = UNSET,
) -> Response[Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault]:
    """SAML Assertion Consumer Service

    Args:
        system_domain_id (str):
        identity_provider_id (str):
        app_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault]
    """

    kwargs = _get_kwargs(
        system_domain_id=system_domain_id,
        identity_provider_id=identity_provider_id,
        app_name=app_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    system_domain_id: str,
    identity_provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    app_name: str | Unset = UNSET,
) -> Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault | None:
    """SAML Assertion Consumer Service

    Args:
        system_domain_id (str):
        identity_provider_id (str):
        app_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAuthSamlAcsBySystemDomainIdByIdentityProviderIdResponseDefault
    """

    return (
        await asyncio_detailed(
            system_domain_id=system_domain_id,
            identity_provider_id=identity_provider_id,
            client=client,
            app_name=app_name,
        )
    ).parsed
