from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_storages_by_storage_id_deletions_by_deletion_id_response_default import (
    DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    storage_id: str,
    deletion_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/storages/{storage_id}/deletions/{deletion_id}/".format(
            storage_id=quote(str(storage_id), safe=""),
            deletion_id=quote(str(deletion_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    storage_id: str,
    deletion_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault]:
    """Delete file deletion job after handling it


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        deletion_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault]
    """

    kwargs = _get_kwargs(
        storage_id=storage_id,
        deletion_id=deletion_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    storage_id: str,
    deletion_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault | None:
    """Delete file deletion job after handling it


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        deletion_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault
    """

    return sync_detailed(
        storage_id=storage_id,
        deletion_id=deletion_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    storage_id: str,
    deletion_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault]:
    """Delete file deletion job after handling it


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        deletion_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault]
    """

    kwargs = _get_kwargs(
        storage_id=storage_id,
        deletion_id=deletion_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    storage_id: str,
    deletion_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault | None:
    """Delete file deletion job after handling it


    Required roles:
     - is_storage_worker

    Args:
        storage_id (str):
        deletion_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteStoragesByStorageIdDeletionsByDeletionIdResponseDefault
    """

    return (
        await asyncio_detailed(
            storage_id=storage_id,
            deletion_id=deletion_id,
            client=client,
        )
    ).parsed
