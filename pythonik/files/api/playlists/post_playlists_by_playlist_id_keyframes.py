from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.playlist_keyframe_create_schema import PlaylistKeyframeCreateSchema
from ...models.post_playlists_by_playlist_id_keyframes_response_default import (
    PostPlaylistsByPlaylistIdKeyframesResponseDefault,
)
from ...types import Response


def _get_kwargs(
    playlist_id: str,
    *,
    body: PlaylistKeyframeCreateSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/playlists/{playlist_id}/keyframes/".format(
            playlist_id=quote(str(playlist_id), safe=""),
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
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
):
    if response.status_code == 201:
        response_201 = PlaylistKeyframeCreateSchema.from_dict(response.json())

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

    response_default = PostPlaylistsByPlaylistIdKeyframesResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
]:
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
    body: PlaylistKeyframeCreateSchema,
) -> Response[
    Any
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
]:
    """Create keyframe and associate to playlist


    Required roles:
     - can_write_keyframes

    Args:
        playlist_id (str):
        body (PlaylistKeyframeCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistKeyframeCreateSchema | PostPlaylistsByPlaylistIdKeyframesResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistKeyframeCreateSchema,
) -> (
    Any
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
    | None
):
    """Create keyframe and associate to playlist


    Required roles:
     - can_write_keyframes

    Args:
        playlist_id (str):
        body (PlaylistKeyframeCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistKeyframeCreateSchema | PostPlaylistsByPlaylistIdKeyframesResponseDefault
    """

    return sync_detailed(
        playlist_id=playlist_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistKeyframeCreateSchema,
) -> Response[
    Any
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
]:
    """Create keyframe and associate to playlist


    Required roles:
     - can_write_keyframes

    Args:
        playlist_id (str):
        body (PlaylistKeyframeCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlaylistKeyframeCreateSchema | PostPlaylistsByPlaylistIdKeyframesResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlaylistKeyframeCreateSchema,
) -> (
    Any
    | PlaylistKeyframeCreateSchema
    | PostPlaylistsByPlaylistIdKeyframesResponseDefault
    | None
):
    """Create keyframe and associate to playlist


    Required roles:
     - can_write_keyframes

    Args:
        playlist_id (str):
        body (PlaylistKeyframeCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlaylistKeyframeCreateSchema | PostPlaylistsByPlaylistIdKeyframesResponseDefault
    """

    return (
        await asyncio_detailed(
            playlist_id=playlist_id,
            client=client,
            body=body,
        )
    ).parsed
