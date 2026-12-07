from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_views_reindex_response_default import (
    PostViewsReindexResponseDefault,
)
from ...models.reindex_metadata_view_schema import ReindexMetadataViewSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params["dc_sync"] = dc_sync

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/views/reindex/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostViewsReindexResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostViewsReindexResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostViewsReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostViewsReindexResponseDefault]:
    """Reindex all metadata views for the current domain


    Required roles:
     - can_reindex_metadata_views

    Args:
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostViewsReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostViewsReindexResponseDefault | None:
    """Reindex all metadata views for the current domain


    Required roles:
     - can_reindex_metadata_views

    Args:
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostViewsReindexResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostViewsReindexResponseDefault]:
    """Reindex all metadata views for the current domain


    Required roles:
     - can_reindex_metadata_views

    Args:
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostViewsReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostViewsReindexResponseDefault | None:
    """Reindex all metadata views for the current domain


    Required roles:
     - can_reindex_metadata_views

    Args:
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostViewsReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
            dc_sync=dc_sync,
        )
    ).parsed
