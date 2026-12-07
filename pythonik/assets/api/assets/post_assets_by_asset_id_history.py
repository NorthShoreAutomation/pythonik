from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.asset_history_schema import AssetHistorySchema
from ...models.post_assets_by_asset_id_history_response_default import (
    PostAssetsByAssetIdHistoryResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    body: AssetHistorySchema,
    update_asset_date_modified: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["update_asset_date_modified"] = update_asset_date_modified

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/assets/{asset_id}/history/".format(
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
) -> Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault:
    if response.status_code == 201:
        response_201 = AssetHistorySchema.from_dict(response.json())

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

    response_default = PostAssetsByAssetIdHistoryResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault]:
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
    body: AssetHistorySchema,
    update_asset_date_modified: bool | Unset = UNSET,
) -> Response[Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault]:
    """Create an asset history entity


    Required roles:
     - can_write_assets_history

    Args:
        asset_id (str):
        update_asset_date_modified (bool | Unset):
        body (AssetHistorySchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        update_asset_date_modified=update_asset_date_modified,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AssetHistorySchema,
    update_asset_date_modified: bool | Unset = UNSET,
) -> Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault | None:
    """Create an asset history entity


    Required roles:
     - can_write_assets_history

    Args:
        asset_id (str):
        update_asset_date_modified (bool | Unset):
        body (AssetHistorySchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        body=body,
        update_asset_date_modified=update_asset_date_modified,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AssetHistorySchema,
    update_asset_date_modified: bool | Unset = UNSET,
) -> Response[Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault]:
    """Create an asset history entity


    Required roles:
     - can_write_assets_history

    Args:
        asset_id (str):
        update_asset_date_modified (bool | Unset):
        body (AssetHistorySchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
        update_asset_date_modified=update_asset_date_modified,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AssetHistorySchema,
    update_asset_date_modified: bool | Unset = UNSET,
) -> Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault | None:
    """Create an asset history entity


    Required roles:
     - can_write_assets_history

    Args:
        asset_id (str):
        update_asset_date_modified (bool | Unset):
        body (AssetHistorySchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AssetHistorySchema | PostAssetsByAssetIdHistoryResponseDefault
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            body=body,
            update_asset_date_modified=update_asset_date_modified,
        )
    ).parsed
