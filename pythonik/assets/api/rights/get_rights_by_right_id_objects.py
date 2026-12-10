from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.assets_schema import AssetsSchema
from ...models.get_rights_by_right_id_objects_response_default import (
    GetRightsByRightIdObjectsResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    right_id: str,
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
        "url": "/v1/rights/{right_id}/objects/".format(
            right_id=quote(str(right_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault:
    if response.status_code == 200:
        response_200 = AssetsSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = GetRightsByRightIdObjectsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault]:
    """Returns the assets a right is assigned to that the user can read

     <br/>Read from the search index, so it follows changes after indexing, and its `total` is a
    cheap<br/>estimate of how many assets the right has.

    Args:
        right_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
        per_page=per_page,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault | None:
    """Returns the assets a right is assigned to that the user can read

     <br/>Read from the search index, so it follows changes after indexing, and its `total` is a
    cheap<br/>estimate of how many assets the right has.

    Args:
        right_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault
    """

    return sync_detailed(
        right_id=right_id,
        client=client,
        per_page=per_page,
        page=page,
    ).parsed


async def asyncio_detailed(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault]:
    """Returns the assets a right is assigned to that the user can read

     <br/>Read from the search index, so it follows changes after indexing, and its `total` is a
    cheap<br/>estimate of how many assets the right has.

    Args:
        right_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
        per_page=per_page,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault | None:
    """Returns the assets a right is assigned to that the user can read

     <br/>Read from the search index, so it follows changes after indexing, and its `total` is a
    cheap<br/>estimate of how many assets the right has.

    Args:
        right_id (str):
        per_page (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AssetsSchema | GetRightsByRightIdObjectsResponseDefault
    """

    return (
        await asyncio_detailed(
            right_id=right_id,
            client=client,
            per_page=per_page,
            page=page,
        )
    ).parsed
