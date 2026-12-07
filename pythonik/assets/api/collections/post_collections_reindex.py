from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_collections_reindex_response_default import (
    PostCollectionsReindexResponseDefault,
)
from ...models.reindex_all_collections_schema import ReindexAllCollectionsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ReindexAllCollectionsSchema | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/collections/reindex/",
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostCollectionsReindexResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostCollectionsReindexResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostCollectionsReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAllCollectionsSchema | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostCollectionsReindexResponseDefault]:
    """Trigger reindexing of all collections


    Required roles:
     - can_reindex_collections

    Args:
        low_priority_indexing (bool | Unset):
        body (ReindexAllCollectionsSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAllCollectionsSchema | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostCollectionsReindexResponseDefault | None:
    """Trigger reindexing of all collections


    Required roles:
     - can_reindex_collections

    Args:
        low_priority_indexing (bool | Unset):
        body (ReindexAllCollectionsSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsReindexResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAllCollectionsSchema | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostCollectionsReindexResponseDefault]:
    """Trigger reindexing of all collections


    Required roles:
     - can_reindex_collections

    Args:
        low_priority_indexing (bool | Unset):
        body (ReindexAllCollectionsSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostCollectionsReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAllCollectionsSchema | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostCollectionsReindexResponseDefault | None:
    """Trigger reindexing of all collections


    Required roles:
     - can_reindex_collections

    Args:
        low_priority_indexing (bool | Unset):
        body (ReindexAllCollectionsSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostCollectionsReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
