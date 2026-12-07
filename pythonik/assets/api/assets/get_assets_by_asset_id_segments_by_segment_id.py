from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_assets_by_asset_id_segments_by_segment_id_response_default import (
    GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault,
)
from ...models.segment_schema import SegmentSchema
from ...types import Response


def _get_kwargs(
    asset_id: str,
    segment_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/assets/{asset_id}/segments/{segment_id}/".format(
            asset_id=quote(str(asset_id), safe=""),
            segment_id=quote(str(segment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema:
    if response.status_code == 200:
        response_200 = SegmentSchema.from_dict(response.json())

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

    response_default = GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: str,
    segment_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema
]:
    """Get a segment by ID


    Required roles:
     - can_read_segments

    Args:
        asset_id (str):
        segment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        segment_id=segment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    segment_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema | None:
    """Get a segment by ID


    Required roles:
     - can_read_segments

    Args:
        asset_id (str):
        segment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema
    """

    return sync_detailed(
        asset_id=asset_id,
        segment_id=segment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    segment_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema
]:
    """Get a segment by ID


    Required roles:
     - can_read_segments

    Args:
        asset_id (str):
        segment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        segment_id=segment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    segment_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema | None:
    """Get a segment by ID


    Required roles:
     - can_read_segments

    Args:
        asset_id (str):
        segment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdSegmentsBySegmentIdResponseDefault | SegmentSchema
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            segment_id=segment_id,
            client=client,
        )
    ).parsed
