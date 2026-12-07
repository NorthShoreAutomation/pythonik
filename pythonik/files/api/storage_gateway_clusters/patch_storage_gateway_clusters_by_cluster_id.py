from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.iconik_storage_gateway_cluster_schema import (
    IconikStorageGatewayClusterSchema,
)
from ...models.patch_storage_gateway_clusters_by_cluster_id_response_default import (
    PatchStorageGatewayClustersByClusterIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    cluster_id: str,
    *,
    body: IconikStorageGatewayClusterSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/storage_gateway_clusters/{cluster_id}/".format(
            cluster_id=quote(str(cluster_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
):
    if response.status_code == 200:
        response_200 = IconikStorageGatewayClusterSchema.from_dict(response.json())

        return response_200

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

    response_default = PatchStorageGatewayClustersByClusterIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cluster_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: IconikStorageGatewayClusterSchema,
) -> Response[
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
]:
    """Update a storage gateway cluster

    Args:
        cluster_id (str):
        body (IconikStorageGatewayClusterSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IconikStorageGatewayClusterSchema | PatchStorageGatewayClustersByClusterIdResponseDefault]
    """

    kwargs = _get_kwargs(
        cluster_id=cluster_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cluster_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: IconikStorageGatewayClusterSchema,
) -> (
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
    | None
):
    """Update a storage gateway cluster

    Args:
        cluster_id (str):
        body (IconikStorageGatewayClusterSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IconikStorageGatewayClusterSchema | PatchStorageGatewayClustersByClusterIdResponseDefault
    """

    return sync_detailed(
        cluster_id=cluster_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    cluster_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: IconikStorageGatewayClusterSchema,
) -> Response[
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
]:
    """Update a storage gateway cluster

    Args:
        cluster_id (str):
        body (IconikStorageGatewayClusterSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IconikStorageGatewayClusterSchema | PatchStorageGatewayClustersByClusterIdResponseDefault]
    """

    kwargs = _get_kwargs(
        cluster_id=cluster_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cluster_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: IconikStorageGatewayClusterSchema,
) -> (
    Any
    | IconikStorageGatewayClusterSchema
    | PatchStorageGatewayClustersByClusterIdResponseDefault
    | None
):
    """Update a storage gateway cluster

    Args:
        cluster_id (str):
        body (IconikStorageGatewayClusterSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IconikStorageGatewayClusterSchema | PatchStorageGatewayClustersByClusterIdResponseDefault
    """

    return (
        await asyncio_detailed(
            cluster_id=cluster_id,
            client=client,
            body=body,
        )
    ).parsed
