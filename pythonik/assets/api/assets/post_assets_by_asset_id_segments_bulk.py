from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bulk_create_segments_schema import BulkCreateSegmentsSchema
from ...models.post_assets_by_asset_id_segments_bulk_response_default import (
    PostAssetsByAssetIdSegmentsBulkResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    body: BulkCreateSegmentsSchema,
    should_reindex_assets: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["should_reindex_assets"] = should_reindex_assets

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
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
) -> Any | PostAssetsByAssetIdSegmentsBulkResponseDefault:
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

    response_default = PostAssetsByAssetIdSegmentsBulkResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostAssetsByAssetIdSegmentsBulkResponseDefault]:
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
    body: BulkCreateSegmentsSchema,
    should_reindex_assets: bool | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdSegmentsBulkResponseDefault]:
    """Create multiple new segments for a single asset

     <br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from, as with a single create - and a
    `version_id`<br/>other than that one or one of the subclip's own is rejected with 400. A batch that
    mixes<br/>those with other segment types is rejected with 400.<br/>On a subclip, time-based metadata
    segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are
    created on the subclip's original asset,<br/>under the version the subclip was cut from, as with a
    single create - and a `version_id`<br/>other than that one or one of the subclip's own is rejected
    with 400. A batch that mixes<br/>those with other segment types is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        should_reindex_assets (bool | Unset):
        body (BulkCreateSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdSegmentsBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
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
    body: BulkCreateSegmentsSchema,
    should_reindex_assets: bool | Unset = UNSET,
) -> Any | PostAssetsByAssetIdSegmentsBulkResponseDefault | None:
    """Create multiple new segments for a single asset

     <br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from, as with a single create - and a
    `version_id`<br/>other than that one or one of the subclip's own is rejected with 400. A batch that
    mixes<br/>those with other segment types is rejected with 400.<br/>On a subclip, time-based metadata
    segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are
    created on the subclip's original asset,<br/>under the version the subclip was cut from, as with a
    single create - and a `version_id`<br/>other than that one or one of the subclip's own is rejected
    with 400. A batch that mixes<br/>those with other segment types is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        should_reindex_assets (bool | Unset):
        body (BulkCreateSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdSegmentsBulkResponseDefault
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        body=body,
        should_reindex_assets=should_reindex_assets,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkCreateSegmentsSchema,
    should_reindex_assets: bool | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdSegmentsBulkResponseDefault]:
    """Create multiple new segments for a single asset

     <br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from, as with a single create - and a
    `version_id`<br/>other than that one or one of the subclip's own is rejected with 400. A batch that
    mixes<br/>those with other segment types is rejected with 400.<br/>On a subclip, time-based metadata
    segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are
    created on the subclip's original asset,<br/>under the version the subclip was cut from, as with a
    single create - and a `version_id`<br/>other than that one or one of the subclip's own is rejected
    with 400. A batch that mixes<br/>those with other segment types is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        should_reindex_assets (bool | Unset):
        body (BulkCreateSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdSegmentsBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        should_reindex_assets=should_reindex_assets,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkCreateSegmentsSchema,
    should_reindex_assets: bool | Unset = UNSET,
) -> Any | PostAssetsByAssetIdSegmentsBulkResponseDefault | None:
    """Create multiple new segments for a single asset

     <br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from, as with a single create - and a
    `version_id`<br/>other than that one or one of the subclip's own is rejected with 400. A batch that
    mixes<br/>those with other segment types is rejected with 400.<br/>On a subclip, time-based metadata
    segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are
    created on the subclip's original asset,<br/>under the version the subclip was cut from, as with a
    single create - and a `version_id`<br/>other than that one or one of the subclip's own is rejected
    with 400. A batch that mixes<br/>those with other segment types is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        should_reindex_assets (bool | Unset):
        body (BulkCreateSegmentsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdSegmentsBulkResponseDefault
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            body=body,
            should_reindex_assets=should_reindex_assets,
        )
    ).parsed
