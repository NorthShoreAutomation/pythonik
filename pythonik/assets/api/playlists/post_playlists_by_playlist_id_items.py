from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.playlist_item_schema import PlaylistItemSchema
from ...models.post_playlists_by_playlist_id_items_response_default import (
    PostPlaylistsByPlaylistIdItemsResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    playlist_id: str,
    *,
    body: PlaylistItemSchema,
    dedupe: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["dedupe"] = dedupe

    params["index_immediately"] = index_immediately

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/playlists/{playlist_id}/items/".format(
            playlist_id=quote(str(playlist_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault:
    if response.status_code == 200:
        response_200 = PlaylistItemSchema.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = PlaylistItemSchema.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 423:
        response_423 = cast(Any, None)
        return response_423

    response_default = PostPlaylistsByPlaylistIdItemsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemSchema,
    dedupe: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault]:
    """Add an item to a playlist


    Required roles:
     - can_add_playlist_items

    Args:
        playlist_id (str):
        dedupe (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistItemSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
        dedupe=dedupe,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemSchema,
    dedupe: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault | None:
    """Add an item to a playlist


    Required roles:
     - can_add_playlist_items

    Args:
        playlist_id (str):
        dedupe (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistItemSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault
    """

    return sync_detailed(
        playlist_id=playlist_id,
        client=client,
        body=body,
        dedupe=dedupe,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemSchema,
    dedupe: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault]:
    """Add an item to a playlist


    Required roles:
     - can_add_playlist_items

    Args:
        playlist_id (str):
        dedupe (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistItemSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
        dedupe=dedupe,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemSchema,
    dedupe: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault | None:
    """Add an item to a playlist


    Required roles:
     - can_add_playlist_items

    Args:
        playlist_id (str):
        dedupe (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistItemSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistItemSchema | PostPlaylistsByPlaylistIdItemsResponseDefault
    """

    return (
        await asyncio_detailed(
            playlist_id=playlist_id,
            client=client,
            body=body,
            dedupe=dedupe,
            index_immediately=index_immediately,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
