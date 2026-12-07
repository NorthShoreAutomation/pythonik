from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bulk_delete_from_favorites_schema import BulkDeleteFromFavoritesSchema
from ...models.delete_favorites_response_default import DeleteFavoritesResponseDefault
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkDeleteFromFavoritesSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/favorites/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault:
    if response.status_code == 200:
        response_200 = BulkDeleteFromFavoritesSchema.from_dict(response.json())

        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    response_default = DeleteFavoritesResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDeleteFromFavoritesSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault]:
    """Deletes multiple saved searches from a list of favorites


    Required roles:
     - can_delete_favorites

    Args:
        index_immediately (bool | Unset):
        body (BulkDeleteFromFavoritesSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDeleteFromFavoritesSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault | None:
    """Deletes multiple saved searches from a list of favorites


    Required roles:
     - can_delete_favorites

    Args:
        index_immediately (bool | Unset):
        body (BulkDeleteFromFavoritesSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDeleteFromFavoritesSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault]:
    """Deletes multiple saved searches from a list of favorites


    Required roles:
     - can_delete_favorites

    Args:
        index_immediately (bool | Unset):
        body (BulkDeleteFromFavoritesSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDeleteFromFavoritesSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault | None:
    """Deletes multiple saved searches from a list of favorites


    Required roles:
     - can_delete_favorites

    Args:
        index_immediately (bool | Unset):
        body (BulkDeleteFromFavoritesSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BulkDeleteFromFavoritesSchema | DeleteFavoritesResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
