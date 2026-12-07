from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_saved_group_response_default import (
    PostSearchSavedGroupResponseDefault,
)
from ...models.saved_search_group_schema import SavedSearchGroupSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SavedSearchGroupSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search/saved/group/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema:
    if response.status_code == 201:
        response_201 = SavedSearchGroupSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostSearchSavedGroupResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SavedSearchGroupSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema]:
    """Create and return saved search group data


    Required roles:
     - can_write_saved_search_groups

    Args:
        index_immediately (bool | Unset):
        body (SavedSearchGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SavedSearchGroupSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema | None:
    """Create and return saved search group data


    Required roles:
     - can_write_saved_search_groups

    Args:
        index_immediately (bool | Unset):
        body (SavedSearchGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema
    """

    return sync_detailed(
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SavedSearchGroupSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema]:
    """Create and return saved search group data


    Required roles:
     - can_write_saved_search_groups

    Args:
        index_immediately (bool | Unset):
        body (SavedSearchGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SavedSearchGroupSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema | None:
    """Create and return saved search group data


    Required roles:
     - can_write_saved_search_groups

    Args:
        index_immediately (bool | Unset):
        body (SavedSearchGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchSavedGroupResponseDefault | SavedSearchGroupSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
