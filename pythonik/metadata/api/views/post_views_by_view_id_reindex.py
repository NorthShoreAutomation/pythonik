from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_views_by_view_id_reindex_response_default import (
    PostViewsByViewIdReindexResponseDefault,
)
from ...models.reindex_metadata_view_schema import ReindexMetadataViewSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    view_id: str,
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
        "url": "/v1/views/{view_id}/reindex/".format(
            view_id=quote(str(view_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostViewsByViewIdReindexResponseDefault:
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

    response_default = PostViewsByViewIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostViewsByViewIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostViewsByViewIdReindexResponseDefault]:
    """Reindex metadata views


    Required roles:
     - can_reindex_metadata_views

    Args:
        view_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostViewsByViewIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostViewsByViewIdReindexResponseDefault | None:
    """Reindex metadata views


    Required roles:
     - can_reindex_metadata_views

    Args:
        view_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostViewsByViewIdReindexResponseDefault
    """

    return sync_detailed(
        view_id=view_id,
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    ).parsed


async def asyncio_detailed(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostViewsByViewIdReindexResponseDefault]:
    """Reindex metadata views


    Required roles:
     - can_reindex_metadata_views

    Args:
        view_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostViewsByViewIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexMetadataViewSchema,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostViewsByViewIdReindexResponseDefault | None:
    """Reindex metadata views


    Required roles:
     - can_reindex_metadata_views

    Args:
        view_id (str):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexMetadataViewSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostViewsByViewIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            view_id=view_id,
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
            dc_sync=dc_sync,
        )
    ).parsed
