from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_scim_resourcetypes_by_resource_response_200 import (
    GetScimResourcetypesByResourceResponse200,
)
from ...models.get_scim_resourcetypes_by_resource_response_default import (
    GetScimResourcetypesByResourceResponseDefault,
)
from ...types import Response


def _get_kwargs(
    resource: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scim/v2/ResourceTypes/{resource}/".format(
            resource=quote(str(resource), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
):
    if response.status_code == 200:
        response_200 = GetScimResourcetypesByResourceResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = GetScimResourcetypesByResourceResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
]:
    """Get a SCIM ResourceType

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimResourcetypesByResourceResponse200 | GetScimResourcetypesByResourceResponseDefault]
    """

    kwargs = _get_kwargs(
        resource=resource,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
    | None
):
    """Get a SCIM ResourceType

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimResourcetypesByResourceResponse200 | GetScimResourcetypesByResourceResponseDefault
    """

    return sync_detailed(
        resource=resource,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
]:
    """Get a SCIM ResourceType

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimResourcetypesByResourceResponse200 | GetScimResourcetypesByResourceResponseDefault]
    """

    kwargs = _get_kwargs(
        resource=resource,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimResourcetypesByResourceResponse200
    | GetScimResourcetypesByResourceResponseDefault
    | None
):
    """Get a SCIM ResourceType

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimResourcetypesByResourceResponse200 | GetScimResourcetypesByResourceResponseDefault
    """

    return (
        await asyncio_detailed(
            resource=resource,
            client=client,
        )
    ).parsed
