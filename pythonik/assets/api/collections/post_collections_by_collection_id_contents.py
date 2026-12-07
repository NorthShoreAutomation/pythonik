from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.collection_content_schema import CollectionContentSchema
from ...models.post_collections_by_collection_id_contents_response_default import (
    PostCollectionsByCollectionIdContentsResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    *,
    body: CollectionContentSchema,
    low_priority_indexing: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/collections/{collection_id}/contents/".format(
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
) -> Any | PostCollectionsByCollectionIdContentsResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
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

    response_default = PostCollectionsByCollectionIdContentsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostCollectionsByCollectionIdContentsResponseDefault]:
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
    body: CollectionContentSchema,
    low_priority_indexing: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostCollectionsByCollectionIdContentsResponseDefault]:
    """Add an object to a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        index_immediately (bool | Unset):
        body (CollectionContentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsByCollectionIdContentsResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionContentSchema,
    low_priority_indexing: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostCollectionsByCollectionIdContentsResponseDefault | None:
    """Add an object to a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        index_immediately (bool | Unset):
        body (CollectionContentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsByCollectionIdContentsResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionContentSchema,
    low_priority_indexing: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostCollectionsByCollectionIdContentsResponseDefault]:
    """Add an object to a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        index_immediately (bool | Unset):
        body (CollectionContentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsByCollectionIdContentsResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionContentSchema,
    low_priority_indexing: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostCollectionsByCollectionIdContentsResponseDefault | None:
    """Add an object to a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        low_priority_indexing (bool | Unset):
        index_immediately (bool | Unset):
        body (CollectionContentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsByCollectionIdContentsResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
            index_immediately=index_immediately,
        )
    ).parsed
