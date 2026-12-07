from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_assets_by_asset_id_reindex_response_default import (
    PostAssetsByAssetIdReindexResponseDefault,
)
from ...models.reindex_asset_schema import ReindexAssetSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    body: ReindexAssetSchema,
    old_parent_id: str | Unset = UNSET,
    new_parent_id: str | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["old_parent_id"] = old_parent_id

    params["new_parent_id"] = new_parent_id

    params["low_priority_indexing"] = low_priority_indexing

    params["dc_sync"] = dc_sync

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/assets/{asset_id}/reindex/".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostAssetsByAssetIdReindexResponseDefault:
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

    response_default = PostAssetsByAssetIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostAssetsByAssetIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAssetSchema,
    old_parent_id: str | Unset = UNSET,
    new_parent_id: str | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdReindexResponseDefault]:
    """Reindex asset


    Required roles:
     - can_reindex_assets

    Args:
        asset_id (str):
        old_parent_id (str | Unset):
        new_parent_id (str | Unset):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexAssetSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAssetSchema,
    old_parent_id: str | Unset = UNSET,
    new_parent_id: str | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostAssetsByAssetIdReindexResponseDefault | None:
    """Reindex asset


    Required roles:
     - can_reindex_assets

    Args:
        asset_id (str):
        old_parent_id (str | Unset):
        new_parent_id (str | Unset):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexAssetSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdReindexResponseDefault
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        body=body,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAssetSchema,
    old_parent_id: str | Unset = UNSET,
    new_parent_id: str | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdReindexResponseDefault]:
    """Reindex asset


    Required roles:
     - can_reindex_assets

    Args:
        asset_id (str):
        old_parent_id (str | Unset):
        new_parent_id (str | Unset):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexAssetSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        old_parent_id=old_parent_id,
        new_parent_id=new_parent_id,
        low_priority_indexing=low_priority_indexing,
        dc_sync=dc_sync,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexAssetSchema,
    old_parent_id: str | Unset = UNSET,
    new_parent_id: str | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
    dc_sync: bool | Unset = UNSET,
) -> Any | PostAssetsByAssetIdReindexResponseDefault | None:
    """Reindex asset


    Required roles:
     - can_reindex_assets

    Args:
        asset_id (str):
        old_parent_id (str | Unset):
        new_parent_id (str | Unset):
        low_priority_indexing (bool | Unset):
        dc_sync (bool | Unset):
        body (ReindexAssetSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            body=body,
            old_parent_id=old_parent_id,
            new_parent_id=new_parent_id,
            low_priority_indexing=low_priority_indexing,
            dc_sync=dc_sync,
        )
    ).parsed
