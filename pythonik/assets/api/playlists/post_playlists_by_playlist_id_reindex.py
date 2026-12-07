from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_playlists_by_playlist_id_reindex_response_default import (
    PostPlaylistsByPlaylistIdReindexResponseDefault,
)
from ...models.reindex_playlist_schema import ReindexPlaylistSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    playlist_id: str,
    *,
    body: ReindexPlaylistSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/playlists/{playlist_id}/reindex/".format(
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
) -> Any | PostPlaylistsByPlaylistIdReindexResponseDefault:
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

    response_default = PostPlaylistsByPlaylistIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostPlaylistsByPlaylistIdReindexResponseDefault]:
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
    body: ReindexPlaylistSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPlaylistsByPlaylistIdReindexResponseDefault]:
    """Reindex the playlist


    Required roles:
     - can_reindex_playlists

    Args:
        playlist_id (str):
        index_immediately (bool | Unset):
        body (ReindexPlaylistSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPlaylistsByPlaylistIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPlaylistSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPlaylistsByPlaylistIdReindexResponseDefault | None:
    """Reindex the playlist


    Required roles:
     - can_reindex_playlists

    Args:
        playlist_id (str):
        index_immediately (bool | Unset):
        body (ReindexPlaylistSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPlaylistsByPlaylistIdReindexResponseDefault
    """

    return sync_detailed(
        playlist_id=playlist_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPlaylistSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPlaylistsByPlaylistIdReindexResponseDefault]:
    """Reindex the playlist


    Required roles:
     - can_reindex_playlists

    Args:
        playlist_id (str):
        index_immediately (bool | Unset):
        body (ReindexPlaylistSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPlaylistsByPlaylistIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPlaylistSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPlaylistsByPlaylistIdReindexResponseDefault | None:
    """Reindex the playlist


    Required roles:
     - can_reindex_playlists

    Args:
        playlist_id (str):
        index_immediately (bool | Unset):
        body (ReindexPlaylistSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPlaylistsByPlaylistIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            playlist_id=playlist_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
