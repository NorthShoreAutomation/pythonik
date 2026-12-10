from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.playlist_item_schema import PlaylistItemSchema
from ...models.playlist_item_update_position_schema import (
    PlaylistItemUpdatePositionSchema,
)
from ...models.put_playlists_by_playlist_id_items_by_item_id_position_response_default import (
    PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    playlist_id: str,
    item_id: str,
    *,
    body: PlaylistItemUpdatePositionSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/playlists/{playlist_id}/items/{item_id}/position/".format(
            playlist_id=quote(str(playlist_id), safe=""),
            item_id=quote(str(item_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
):
    if response.status_code == 200:
        response_200 = PlaylistItemSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 423:
        response_423 = cast(Any, None)
        return response_423

    response_default = (
        PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    playlist_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemUpdatePositionSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
]:
    """Update a playlist item position


    Required roles:
     - can_update_playlist_items_position

    Args:
        playlist_id (str):
        item_id (str):
        index_immediately (bool | Unset):
        body (PlaylistItemUpdatePositionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistItemSchema | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        item_id=item_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    playlist_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemUpdatePositionSchema,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
    | None
):
    """Update a playlist item position


    Required roles:
     - can_update_playlist_items_position

    Args:
        playlist_id (str):
        item_id (str):
        index_immediately (bool | Unset):
        body (PlaylistItemUpdatePositionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistItemSchema | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
    """

    return sync_detailed(
        playlist_id=playlist_id,
        item_id=item_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    playlist_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemUpdatePositionSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
]:
    """Update a playlist item position


    Required roles:
     - can_update_playlist_items_position

    Args:
        playlist_id (str):
        item_id (str):
        index_immediately (bool | Unset):
        body (PlaylistItemUpdatePositionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistItemSchema | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        item_id=item_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    playlist_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistItemUpdatePositionSchema,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PlaylistItemSchema
    | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
    | None
):
    """Update a playlist item position


    Required roles:
     - can_update_playlist_items_position

    Args:
        playlist_id (str):
        item_id (str):
        index_immediately (bool | Unset):
        body (PlaylistItemUpdatePositionSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistItemSchema | PutPlaylistsByPlaylistIdItemsByItemIdPositionResponseDefault
    """

    return (
        await asyncio_detailed(
            playlist_id=playlist_id,
            item_id=item_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
