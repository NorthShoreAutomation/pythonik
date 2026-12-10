from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_playlists_by_playlist_id_items_response_default import (
    DeletePlaylistsByPlaylistIdItemsResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    playlist_id: str,
    *,
    object_type: str,
    object_id: str,
    version_id: str | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["object_type"] = object_type

    params["object_id"] = object_id

    params["version_id"] = version_id

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/playlists/{playlist_id}/items/".format(
            playlist_id=quote(str(playlist_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeletePlaylistsByPlaylistIdItemsResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    response_default = DeletePlaylistsByPlaylistIdItemsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeletePlaylistsByPlaylistIdItemsResponseDefault]:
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
    object_type: str,
    object_id: str,
    version_id: str | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | DeletePlaylistsByPlaylistIdItemsResponseDefault]:
    """Delete every item of a playlist that points at an object in a version


    Required roles:
     - can_delete_playlist_items

    Args:
        playlist_id (str):
        object_type (str):
        object_id (str):
        version_id (str | Unset):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeletePlaylistsByPlaylistIdItemsResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        object_type=object_type,
        object_id=object_id,
        version_id=version_id,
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
    object_type: str,
    object_id: str,
    version_id: str | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Any | DeletePlaylistsByPlaylistIdItemsResponseDefault | None:
    """Delete every item of a playlist that points at an object in a version


    Required roles:
     - can_delete_playlist_items

    Args:
        playlist_id (str):
        object_type (str):
        object_id (str):
        version_id (str | Unset):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeletePlaylistsByPlaylistIdItemsResponseDefault
    """

    return sync_detailed(
        playlist_id=playlist_id,
        client=client,
        object_type=object_type,
        object_id=object_id,
        version_id=version_id,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    object_type: str,
    object_id: str,
    version_id: str | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | DeletePlaylistsByPlaylistIdItemsResponseDefault]:
    """Delete every item of a playlist that points at an object in a version


    Required roles:
     - can_delete_playlist_items

    Args:
        playlist_id (str):
        object_type (str):
        object_id (str):
        version_id (str | Unset):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeletePlaylistsByPlaylistIdItemsResponseDefault]
    """

    kwargs = _get_kwargs(
        playlist_id=playlist_id,
        object_type=object_type,
        object_id=object_id,
        version_id=version_id,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    playlist_id: str,
    *,
    client: AuthenticatedClient | Client,
    object_type: str,
    object_id: str,
    version_id: str | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
) -> Any | DeletePlaylistsByPlaylistIdItemsResponseDefault | None:
    """Delete every item of a playlist that points at an object in a version


    Required roles:
     - can_delete_playlist_items

    Args:
        playlist_id (str):
        object_type (str):
        object_id (str):
        version_id (str | Unset):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeletePlaylistsByPlaylistIdItemsResponseDefault
    """

    return (
        await asyncio_detailed(
            playlist_id=playlist_id,
            client=client,
            object_type=object_type,
            object_id=object_id,
            version_id=version_id,
            index_immediately=index_immediately,
        )
    ).parsed
