from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.playlist_create_schema import PlaylistCreateSchema
from ...models.playlist_schema import PlaylistSchema
from ...models.post_playlists_response_default import PostPlaylistsResponseDefault
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PlaylistCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["apply_default_acls"] = apply_default_acls

    params["index_immediately"] = index_immediately

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/playlists/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PlaylistSchema | PostPlaylistsResponseDefault:
    if response.status_code == 201:
        response_201 = PlaylistSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostPlaylistsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PlaylistSchema | PostPlaylistsResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PlaylistSchema | PostPlaylistsResponseDefault]:
    """Create a new playlist


    Required roles:
     - can_create_playlists

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistSchema | PostPlaylistsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PlaylistSchema | PostPlaylistsResponseDefault | None:
    """Create a new playlist


    Required roles:
     - can_create_playlists

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistSchema | PostPlaylistsResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PlaylistSchema | PostPlaylistsResponseDefault]:
    """Create a new playlist


    Required roles:
     - can_create_playlists

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistSchema | PostPlaylistsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PlaylistSchema | PostPlaylistsResponseDefault | None:
    """Create a new playlist


    Required roles:
     - can_create_playlists

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PlaylistCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistSchema | PostPlaylistsResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            apply_default_acls=apply_default_acls,
            index_immediately=index_immediately,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
