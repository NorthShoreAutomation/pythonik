from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_assets_by_asset_id_segments_response_default import (
    PostAssetsByAssetIdSegmentsResponseDefault,
)
from ...models.segment_schema import SegmentSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    body: SegmentSchema,
    ignore_reindexing: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
    share_user_email: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(share_user_email, Unset):
        headers["Share-User-Email"] = share_user_email

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params["should_reindex_assets"] = should_reindex_assets

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/assets/{asset_id}/segments/".format(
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
) -> Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema:
    if response.status_code == 201:
        response_201 = SegmentSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PostAssetsByAssetIdSegmentsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema]:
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
    body: SegmentSchema,
    ignore_reindexing: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
    share_user_email: str | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema]:
    """Create a new segment

     <br/>Comments are segments with `segment_type` set to `COMMENT`.<br/>A comment can be created
    directly with status `AWAITED`. When `status` is not<br/>specified the segment is created with
    status `ACTIVE`.<br/>An `AWAITED` comment is not posted yet: nobody is notified about it, and
    segment<br/>listings leave it out unless they filter on `status`, until it is updated to
    `ACTIVE`.<br/><br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from. A `version_id`, if given, must be
    that<br/>version or one of the subclip's own; any other is rejected with 400.<br/>Comments are
    segments with `segment_type` set to `COMMENT`.<br/>A comment can be created directly with status
    `AWAITED`. When `status` is not<br/>specified the segment is created with status `ACTIVE`.<br/>An
    `AWAITED` comment is not posted yet: nobody is notified about it, and segment<br/>listings leave it
    out unless they filter on `status`, until it is updated to `ACTIVE`.<br/><br/>On a subclip, time-
    based metadata segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION,
    SEMANTIC_VISUAL) are created on the subclip's original asset,<br/>under the version the subclip was
    cut from. A `version_id`, if given, must be that<br/>version or one of the subclip's own; any other
    is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        ignore_reindexing (bool | Unset):
        should_reindex_assets (bool | Unset):
        share_user_email (str | Unset):
        body (SegmentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        ignore_reindexing=ignore_reindexing,
        should_reindex_assets=should_reindex_assets,
        share_user_email=share_user_email,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentSchema,
    ignore_reindexing: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
    share_user_email: str | Unset = UNSET,
) -> Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema | None:
    """Create a new segment

     <br/>Comments are segments with `segment_type` set to `COMMENT`.<br/>A comment can be created
    directly with status `AWAITED`. When `status` is not<br/>specified the segment is created with
    status `ACTIVE`.<br/>An `AWAITED` comment is not posted yet: nobody is notified about it, and
    segment<br/>listings leave it out unless they filter on `status`, until it is updated to
    `ACTIVE`.<br/><br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from. A `version_id`, if given, must be
    that<br/>version or one of the subclip's own; any other is rejected with 400.<br/>Comments are
    segments with `segment_type` set to `COMMENT`.<br/>A comment can be created directly with status
    `AWAITED`. When `status` is not<br/>specified the segment is created with status `ACTIVE`.<br/>An
    `AWAITED` comment is not posted yet: nobody is notified about it, and segment<br/>listings leave it
    out unless they filter on `status`, until it is updated to `ACTIVE`.<br/><br/>On a subclip, time-
    based metadata segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION,
    SEMANTIC_VISUAL) are created on the subclip's original asset,<br/>under the version the subclip was
    cut from. A `version_id`, if given, must be that<br/>version or one of the subclip's own; any other
    is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        ignore_reindexing (bool | Unset):
        should_reindex_assets (bool | Unset):
        share_user_email (str | Unset):
        body (SegmentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        body=body,
        ignore_reindexing=ignore_reindexing,
        should_reindex_assets=should_reindex_assets,
        share_user_email=share_user_email,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentSchema,
    ignore_reindexing: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
    share_user_email: str | Unset = UNSET,
) -> Response[Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema]:
    """Create a new segment

     <br/>Comments are segments with `segment_type` set to `COMMENT`.<br/>A comment can be created
    directly with status `AWAITED`. When `status` is not<br/>specified the segment is created with
    status `ACTIVE`.<br/>An `AWAITED` comment is not posted yet: nobody is notified about it, and
    segment<br/>listings leave it out unless they filter on `status`, until it is updated to
    `ACTIVE`.<br/><br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from. A `version_id`, if given, must be
    that<br/>version or one of the subclip's own; any other is rejected with 400.<br/>Comments are
    segments with `segment_type` set to `COMMENT`.<br/>A comment can be created directly with status
    `AWAITED`. When `status` is not<br/>specified the segment is created with status `ACTIVE`.<br/>An
    `AWAITED` comment is not posted yet: nobody is notified about it, and segment<br/>listings leave it
    out unless they filter on `status`, until it is updated to `ACTIVE`.<br/><br/>On a subclip, time-
    based metadata segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION,
    SEMANTIC_VISUAL) are created on the subclip's original asset,<br/>under the version the subclip was
    cut from. A `version_id`, if given, must be that<br/>version or one of the subclip's own; any other
    is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        ignore_reindexing (bool | Unset):
        should_reindex_assets (bool | Unset):
        share_user_email (str | Unset):
        body (SegmentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        ignore_reindexing=ignore_reindexing,
        should_reindex_assets=should_reindex_assets,
        share_user_email=share_user_email,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentSchema,
    ignore_reindexing: bool | Unset = UNSET,
    should_reindex_assets: bool | Unset = UNSET,
    share_user_email: str | Unset = UNSET,
) -> Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema | None:
    """Create a new segment

     <br/>Comments are segments with `segment_type` set to `COMMENT`.<br/>A comment can be created
    directly with status `AWAITED`. When `status` is not<br/>specified the segment is created with
    status `ACTIVE`.<br/>An `AWAITED` comment is not posted yet: nobody is notified about it, and
    segment<br/>listings leave it out unless they filter on `status`, until it is updated to
    `ACTIVE`.<br/><br/>On a subclip, time-based metadata segments (TAG, GENERIC, TRANSCRIPTION,
    SHOT,<br/>SEMANTIC_TRANSCRIPTION, SEMANTIC_VISUAL) are created on the subclip's original
    asset,<br/>under the version the subclip was cut from. A `version_id`, if given, must be
    that<br/>version or one of the subclip's own; any other is rejected with 400.<br/>Comments are
    segments with `segment_type` set to `COMMENT`.<br/>A comment can be created directly with status
    `AWAITED`. When `status` is not<br/>specified the segment is created with status `ACTIVE`.<br/>An
    `AWAITED` comment is not posted yet: nobody is notified about it, and segment<br/>listings leave it
    out unless they filter on `status`, until it is updated to `ACTIVE`.<br/><br/>On a subclip, time-
    based metadata segments (TAG, GENERIC, TRANSCRIPTION, SHOT,<br/>SEMANTIC_TRANSCRIPTION,
    SEMANTIC_VISUAL) are created on the subclip's original asset,<br/>under the version the subclip was
    cut from. A `version_id`, if given, must be that<br/>version or one of the subclip's own; any other
    is rejected with 400.
    Required roles:
     - can_create_segments

    Args:
        asset_id (str):
        ignore_reindexing (bool | Unset):
        should_reindex_assets (bool | Unset):
        share_user_email (str | Unset):
        body (SegmentSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostAssetsByAssetIdSegmentsResponseDefault | SegmentSchema
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
            should_reindex_assets=should_reindex_assets,
            share_user_email=share_user_email,
        )
    ).parsed
