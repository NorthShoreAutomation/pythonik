from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_system_domains_response_default import (
    PostSystemDomainsResponseDefault,
)
from ...models.system_domain_super_admin_schema import SystemDomainSuperAdminSchema
from ...types import Response


def _get_kwargs(
    *,
    body: SystemDomainSuperAdminSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/system_domains/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema:
    if response.status_code == 201:
        response_201 = SystemDomainSuperAdminSchema.from_dict(response.json())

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

    response_default = PostSystemDomainsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SystemDomainSuperAdminSchema,
) -> Response[Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema]:
    """Create a new system domain

    Args:
        body (SystemDomainSuperAdminSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SystemDomainSuperAdminSchema,
) -> Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema | None:
    """Create a new system domain

    Args:
        body (SystemDomainSuperAdminSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SystemDomainSuperAdminSchema,
) -> Response[Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema]:
    """Create a new system domain

    Args:
        body (SystemDomainSuperAdminSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SystemDomainSuperAdminSchema,
) -> Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema | None:
    """Create a new system domain

    Args:
        body (SystemDomainSuperAdminSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSystemDomainsResponseDefault | SystemDomainSuperAdminSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
