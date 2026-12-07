from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.metadata_filling_playground_run_schema import (
    MetadataFillingPlaygroundRunSchema,
)
from ...models.metadata_filling_playground_schema import MetadataFillingPlaygroundSchema
from ...models.post_metadata_filling_playground_views_by_view_id_assets_by_asset_id_response_default import (
    PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    view_id: str,
    asset_id: str,
    *,
    body: MetadataFillingPlaygroundSchema | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/metadata_filling/playground/views/{view_id}/assets/{asset_id}/".format(
            view_id=quote(str(view_id), safe=""),
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
):
    if response.status_code == 202:
        response_202 = MetadataFillingPlaygroundRunSchema.from_dict(response.json())

        return response_202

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    response_default = PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    view_id: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MetadataFillingPlaygroundSchema | Unset = UNSET,
) -> Response[
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
]:
    """Run the AI metadata playground for one asset of a metadata view


    Required roles:
     - can_write_metadata_views
    - can_write_metadata_fields

    Args:
        view_id (str):
        asset_id (str):
        body (MetadataFillingPlaygroundSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MetadataFillingPlaygroundRunSchema | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        asset_id=asset_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    view_id: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MetadataFillingPlaygroundSchema | Unset = UNSET,
) -> (
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
    | None
):
    """Run the AI metadata playground for one asset of a metadata view


    Required roles:
     - can_write_metadata_views
    - can_write_metadata_fields

    Args:
        view_id (str):
        asset_id (str):
        body (MetadataFillingPlaygroundSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MetadataFillingPlaygroundRunSchema | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
    """

    return sync_detailed(
        view_id=view_id,
        asset_id=asset_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    view_id: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MetadataFillingPlaygroundSchema | Unset = UNSET,
) -> Response[
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
]:
    """Run the AI metadata playground for one asset of a metadata view


    Required roles:
     - can_write_metadata_views
    - can_write_metadata_fields

    Args:
        view_id (str):
        asset_id (str):
        body (MetadataFillingPlaygroundSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MetadataFillingPlaygroundRunSchema | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        asset_id=asset_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    view_id: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MetadataFillingPlaygroundSchema | Unset = UNSET,
) -> (
    Any
    | MetadataFillingPlaygroundRunSchema
    | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
    | None
):
    """Run the AI metadata playground for one asset of a metadata view


    Required roles:
     - can_write_metadata_views
    - can_write_metadata_fields

    Args:
        view_id (str):
        asset_id (str):
        body (MetadataFillingPlaygroundSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MetadataFillingPlaygroundRunSchema | PostMetadataFillingPlaygroundViewsByViewIdAssetsByAssetIdResponseDefault
    """

    return (
        await asyncio_detailed(
            view_id=view_id,
            asset_id=asset_id,
            client=client,
            body=body,
        )
    ).parsed
