from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bulk_edit_asset_segments_schema import BulkEditAssetSegmentsSchema
from ...models.put_assets_by_asset_id_segments_bulk_response_default import (
    PutAssetsByAssetIdSegmentsBulkResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    body: BulkEditAssetSegmentsSchema,
    generate_subclip_keyframes: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["generate_subclip_keyframes"] = generate_subclip_keyframes

    params["should_reindex_assets"] = should_reindex_assets

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/assets/{asset_id}/segments/bulk/".format(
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
) -> Any | PutAssetsByAssetIdSegmentsBulkResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PutAssetsByAssetIdSegmentsBulkResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PutAssetsByAssetIdSegmentsBulkResponseDefault]:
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
    body: BulkEditAssetSegmentsSchema,
    generate_subclip_keyframes: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
) -> Response[Any | PutAssetsByAssetIdSegmentsBulkResponseDefault]:
    """Edit multiple asset segments


    Required roles:
     - can_write_segments

    Args:
        asset_id (str):
        generate_subclip_keyframes (bool | Unset):
        should_reindex_assets (bool | Unset):
        body (BulkEditAssetSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutAssetsByAssetIdSegmentsBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        generate_subclip_keyframes=generate_subclip_keyframes,
        should_reindex_assets=should_reindex_assets,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkEditAssetSegmentsSchema,
    generate_subclip_keyframes: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
) -> Any | PutAssetsByAssetIdSegmentsBulkResponseDefault | None:
    """Edit multiple asset segments


    Required roles:
     - can_write_segments

    Args:
        asset_id (str):
        generate_subclip_keyframes (bool | Unset):
        should_reindex_assets (bool | Unset):
        body (BulkEditAssetSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutAssetsByAssetIdSegmentsBulkResponseDefault
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        body=body,
        generate_subclip_keyframes=generate_subclip_keyframes,
        should_reindex_assets=should_reindex_assets,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkEditAssetSegmentsSchema,
    generate_subclip_keyframes: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
) -> Response[Any | PutAssetsByAssetIdSegmentsBulkResponseDefault]:
    """Edit multiple asset segments


    Required roles:
     - can_write_segments

    Args:
        asset_id (str):
        generate_subclip_keyframes (bool | Unset):
        should_reindex_assets (bool | Unset):
        body (BulkEditAssetSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutAssetsByAssetIdSegmentsBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        generate_subclip_keyframes=generate_subclip_keyframes,
        should_reindex_assets=should_reindex_assets,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkEditAssetSegmentsSchema,
    generate_subclip_keyframes: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
) -> Any | PutAssetsByAssetIdSegmentsBulkResponseDefault | None:
    """Edit multiple asset segments


    Required roles:
     - can_write_segments

    Args:
        asset_id (str):
        generate_subclip_keyframes (bool | Unset):
        should_reindex_assets (bool | Unset):
        body (BulkEditAssetSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutAssetsByAssetIdSegmentsBulkResponseDefault
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            body=body,
            generate_subclip_keyframes=generate_subclip_keyframes,
            should_reindex_assets=should_reindex_assets,
        )
    ).parsed
