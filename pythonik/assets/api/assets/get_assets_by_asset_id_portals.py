from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_assets_by_asset_id_portals_response_default import (
    GetAssetsByAssetIdPortalsResponseDefault,
)
from ...models.portals_schema import PortalsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["per_page"] = per_page

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/assets/{asset_id}/portals/".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema:
    if response.status_code == 200:
        response_200 = PortalsSchema.from_dict(response.json())

        return response_200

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

    response_default = GetAssetsByAssetIdPortalsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema]:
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
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema]:
    """Returns the portals an asset is in

     <br/>Lists the portals whose playlist holds this asset directly and that the user can
    read<br/>(admins see all). The list is empty when portals are off for the domain.<br/>Lists the
    portals whose playlist holds this asset directly and that the user can read<br/>(admins see all).
    The list is empty when portals are off for the domain.
    Required roles:
     - can_read_portals

    Args:
        asset_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        per_page=per_page,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema | None:
    """Returns the portals an asset is in

     <br/>Lists the portals whose playlist holds this asset directly and that the user can
    read<br/>(admins see all). The list is empty when portals are off for the domain.<br/>Lists the
    portals whose playlist holds this asset directly and that the user can read<br/>(admins see all).
    The list is empty when portals are off for the domain.
    Required roles:
     - can_read_portals

    Args:
        asset_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        per_page=per_page,
        page=page,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema]:
    """Returns the portals an asset is in

     <br/>Lists the portals whose playlist holds this asset directly and that the user can
    read<br/>(admins see all). The list is empty when portals are off for the domain.<br/>Lists the
    portals whose playlist holds this asset directly and that the user can read<br/>(admins see all).
    The list is empty when portals are off for the domain.
    Required roles:
     - can_read_portals

    Args:
        asset_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        per_page=per_page,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema | None:
    """Returns the portals an asset is in

     <br/>Lists the portals whose playlist holds this asset directly and that the user can
    read<br/>(admins see all). The list is empty when portals are off for the domain.<br/>Lists the
    portals whose playlist holds this asset directly and that the user can read<br/>(admins see all).
    The list is empty when portals are off for the domain.
    Required roles:
     - can_read_portals

    Args:
        asset_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdPortalsResponseDefault | PortalsSchema
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            per_page=per_page,
            page=page,
        )
    ).parsed
