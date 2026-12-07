from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_storages_by_storage_id_logs_response_201 import (
    PostStoragesByStorageIdLogsResponse201,
)
from ...models.post_storages_by_storage_id_logs_response_default import (
    PostStoragesByStorageIdLogsResponseDefault,
)
from ...models.upload_iconik_storage_gateway_logs_schema import (
    UploadIconikStorageGatewayLogsSchema,
)
from ...types import Response


def _get_kwargs(
    storage_id: str,
    *,
    body: UploadIconikStorageGatewayLogsSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/storages/{storage_id}/logs/".format(
            storage_id=quote(str(storage_id), safe=""),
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
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
):
    if response.status_code == 201:
        response_201 = PostStoragesByStorageIdLogsResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    response_default = PostStoragesByStorageIdLogsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    storage_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadIconikStorageGatewayLogsSchema,
) -> Response[
    Any
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
]:
    """Upload storage logs


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        body (UploadIconikStorageGatewayLogsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostStoragesByStorageIdLogsResponse201 | PostStoragesByStorageIdLogsResponseDefault]
    """

    kwargs = _get_kwargs(
        storage_id=storage_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    storage_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadIconikStorageGatewayLogsSchema,
) -> (
    Any
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
    | None
):
    """Upload storage logs


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        body (UploadIconikStorageGatewayLogsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostStoragesByStorageIdLogsResponse201 | PostStoragesByStorageIdLogsResponseDefault
    """

    return sync_detailed(
        storage_id=storage_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    storage_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadIconikStorageGatewayLogsSchema,
) -> Response[
    Any
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
]:
    """Upload storage logs


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        body (UploadIconikStorageGatewayLogsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostStoragesByStorageIdLogsResponse201 | PostStoragesByStorageIdLogsResponseDefault]
    """

    kwargs = _get_kwargs(
        storage_id=storage_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    storage_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadIconikStorageGatewayLogsSchema,
) -> (
    Any
    | PostStoragesByStorageIdLogsResponse201
    | PostStoragesByStorageIdLogsResponseDefault
    | None
):
    """Upload storage logs


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        body (UploadIconikStorageGatewayLogsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostStoragesByStorageIdLogsResponse201 | PostStoragesByStorageIdLogsResponseDefault
    """

    return (
        await asyncio_detailed(
            storage_id=storage_id,
            client=client,
            body=body,
        )
    ).parsed
