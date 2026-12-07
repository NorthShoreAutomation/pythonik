from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_collections_by_collection_id_reindex_response_default import (
    PostCollectionsByCollectionIdReindexResponseDefault,
)
from ...models.reindex_collection_schema import ReindexCollectionSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    *,
    body: ReindexCollectionSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
    old_parent_id: UUID | Unset = UNSET,
    new_parent_id: UUID | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params["dc_sync"] = dc_sync

    json_old_parent_id: str | Unset = UNSET
    if not isinstance(old_parent_id, Unset):
        json_old_parent_id = str(old_parent_id)
    params["old_parent_id"] = json_old_parent_id

    json_new_parent_id: str | Unset = UNSET
    if not isinstance(new_parent_id, Unset):
        json_new_parent_id = str(new_parent_id)
    params["new_parent_id"] = json_new_parent_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/collections/{collection_id}/reindex/".format(
            collection_id=quote(str(collection_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostCollectionsByCollectionIdReindexResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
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

    response_default = PostCollectionsByCollectionIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostCollectionsByCollectionIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexCollectionSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
    old_parent_id: UUID | Unset = UNSET,
    new_parent_id: UUID | Unset = UNSET,
) -> Response[Any | PostCollectionsByCollectionIdReindexResponseDefault]:
    """Reindex collection


    Required roles:
     - can_reindex_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        old_parent_id (UUID | Unset):
        new_parent_id (UUID | Unset):
        body (ReindexCollectionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsByCollectionIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexCollectionSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
    old_parent_id: UUID | Unset = UNSET,
    new_parent_id: UUID | Unset = UNSET,
) -> Any | PostCollectionsByCollectionIdReindexResponseDefault | None:
    """Reindex collection


    Required roles:
     - can_reindex_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        old_parent_id (UUID | Unset):
        new_parent_id (UUID | Unset):
        body (ReindexCollectionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsByCollectionIdReindexResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexCollectionSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
    old_parent_id: UUID | Unset = UNSET,
    new_parent_id: UUID | Unset = UNSET,
) -> Response[Any | PostCollectionsByCollectionIdReindexResponseDefault]:
    """Reindex collection


    Required roles:
     - can_reindex_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        old_parent_id (UUID | Unset):
        new_parent_id (UUID | Unset):
        body (ReindexCollectionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsByCollectionIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexCollectionSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
    old_parent_id: UUID | Unset = UNSET,
    new_parent_id: UUID | Unset = UNSET,
) -> Any | PostCollectionsByCollectionIdReindexResponseDefault | None:
    """Reindex collection


    Required roles:
     - can_reindex_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        old_parent_id (UUID | Unset):
        new_parent_id (UUID | Unset):
        body (ReindexCollectionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsByCollectionIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
            dc_sync=dc_sync,
            old_parent_id=old_parent_id,
            new_parent_id=new_parent_id,
        )
    ).parsed
