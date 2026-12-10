from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_scim_resourcetypes_response_200 import (
    GetScimResourcetypesResponse200,
)
from ...models.get_scim_resourcetypes_response_default import (
    GetScimResourcetypesResponseDefault,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scim/v2/ResourceTypes/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault:
    if response.status_code == 200:
        response_200 = GetScimResourcetypesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    response_default = GetScimResourcetypesResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault
]:
    """List SCIM ResourceTypes

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault | None:
    """List SCIM ResourceTypes

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault
]:
    """List SCIM ResourceTypes

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault | None:
    """List SCIM ResourceTypes

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimResourcetypesResponse200 | GetScimResourcetypesResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
