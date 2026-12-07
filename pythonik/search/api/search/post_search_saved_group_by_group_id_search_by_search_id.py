from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_saved_group_by_group_id_search_by_search_id_response_default import (
    PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    group_id: str,
    search_id: str,
    *,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search/saved/group/{group_id}/search/{search_id}/".format(
            group_id=quote(str(group_id), safe=""),
            search_id=quote(str(search_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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

    response_default = (
        PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    search_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault]:
    """Adds saved search to group


    Required roles:
     - can_write_saved_searches

    Args:
        group_id (str):
        search_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        search_id=search_id,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    search_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault | None:
    """Adds saved search to group


    Required roles:
     - can_write_saved_searches

    Args:
        group_id (str):
        search_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault
    """

    return sync_detailed(
        group_id=group_id,
        search_id=search_id,
        client=client,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    search_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault]:
    """Adds saved search to group


    Required roles:
     - can_write_saved_searches

    Args:
        group_id (str):
        search_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        search_id=search_id,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    search_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault | None:
    """Adds saved search to group


    Required roles:
     - can_write_saved_searches

    Args:
        group_id (str):
        search_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchSavedGroupByGroupIdSearchBySearchIdResponseDefault
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            search_id=search_id,
            client=client,
            index_immediately=index_immediately,
        )
    ).parsed
