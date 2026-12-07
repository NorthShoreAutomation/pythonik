from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.multi_domain_login_schema import MultiDomainLoginSchema
from ...models.post_auth_multidomain_login_response_default import (
    PostAuthMultidomainLoginResponseDefault,
)
from ...models.token_schema import TokenSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MultiDomainLoginSchema,
    grant_type: str | Unset = UNSET,
    temp_auth_token: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Temp-Auth-Token"] = temp_auth_token

    params: dict[str, Any] = {}

    params["grant_type"] = grant_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/auth/multidomain/login/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostAuthMultidomainLoginResponseDefault | TokenSchema:
    if response.status_code == 201:
        response_201 = TokenSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PostAuthMultidomainLoginResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostAuthMultidomainLoginResponseDefault | TokenSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MultiDomainLoginSchema,
    grant_type: str | Unset = UNSET,
    temp_auth_token: str,
) -> Response[Any | PostAuthMultidomainLoginResponseDefault | TokenSchema]:
    """Login by using temp token

    Args:
        grant_type (str | Unset):
        temp_auth_token (str):
        body (MultiDomainLoginSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAuthMultidomainLoginResponseDefault | TokenSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        grant_type=grant_type,
        temp_auth_token=temp_auth_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MultiDomainLoginSchema,
    grant_type: str | Unset = UNSET,
    temp_auth_token: str,
) -> Any | PostAuthMultidomainLoginResponseDefault | TokenSchema | None:
    """Login by using temp token

    Args:
        grant_type (str | Unset):
        temp_auth_token (str):
        body (MultiDomainLoginSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAuthMultidomainLoginResponseDefault | TokenSchema
    """

    return sync_detailed(
        client=client,
        body=body,
        grant_type=grant_type,
        temp_auth_token=temp_auth_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MultiDomainLoginSchema,
    grant_type: str | Unset = UNSET,
    temp_auth_token: str,
) -> Response[Any | PostAuthMultidomainLoginResponseDefault | TokenSchema]:
    """Login by using temp token

    Args:
        grant_type (str | Unset):
        temp_auth_token (str):
        body (MultiDomainLoginSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAuthMultidomainLoginResponseDefault | TokenSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        grant_type=grant_type,
        temp_auth_token=temp_auth_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MultiDomainLoginSchema,
    grant_type: str | Unset = UNSET,
    temp_auth_token: str,
) -> Any | PostAuthMultidomainLoginResponseDefault | TokenSchema | None:
    """Login by using temp token

    Args:
        grant_type (str | Unset):
        temp_auth_token (str):
        body (MultiDomainLoginSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAuthMultidomainLoginResponseDefault | TokenSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            grant_type=grant_type,
            temp_auth_token=temp_auth_token,
        )
    ).parsed
