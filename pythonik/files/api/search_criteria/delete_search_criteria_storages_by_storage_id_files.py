from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_search_criteria_storages_by_storage_id_files_response_default import (
    DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault,
)
from ...models.search_storage_files_delete_bulk_schema import (
    SearchStorageFilesDeleteBulkSchema,
)
from ...types import Response


def _get_kwargs(
    storage_id: str,
    *,
    body: SearchStorageFilesDeleteBulkSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/search_criteria/storages/{storage_id}/files/".format(
            storage_id=quote(str(storage_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = (
        DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault]:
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
    body: SearchStorageFilesDeleteBulkSchema,
) -> Response[Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault]:
    """Delete files from a particular storage from the results of a search


    Required roles:
     - can_read_storages
    - can_delete_files
    - can_search

    Args:
        storage_id (str):
        body (SearchStorageFilesDeleteBulkSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault]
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
    body: SearchStorageFilesDeleteBulkSchema,
) -> Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault | None:
    """Delete files from a particular storage from the results of a search


    Required roles:
     - can_read_storages
    - can_delete_files
    - can_search

    Args:
        storage_id (str):
        body (SearchStorageFilesDeleteBulkSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault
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
    body: SearchStorageFilesDeleteBulkSchema,
) -> Response[Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault]:
    """Delete files from a particular storage from the results of a search


    Required roles:
     - can_read_storages
    - can_delete_files
    - can_search

    Args:
        storage_id (str):
        body (SearchStorageFilesDeleteBulkSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault]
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
    body: SearchStorageFilesDeleteBulkSchema,
) -> Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault | None:
    """Delete files from a particular storage from the results of a search


    Required roles:
     - can_read_storages
    - can_delete_files
    - can_search

    Args:
        storage_id (str):
        body (SearchStorageFilesDeleteBulkSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteSearchCriteriaStoragesByStorageIdFilesResponseDefault
    """

    return (
        await asyncio_detailed(
            storage_id=storage_id,
            client=client,
            body=body,
        )
    ).parsed
