from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.destination_account_items_schema import DestinationAccountItemsSchema
from ...models.get_publications_destinations_accounts_response_default import (
    GetPublicationsDestinationsAccountsResponseDefault,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/publications/destinations/accounts/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
):
    if response.status_code == 200:
        response_200 = DestinationAccountItemsSchema.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    response_default = GetPublicationsDestinationsAccountsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
]:
    """Returns the destination accounts the caller is allowed to publish to


    Required roles:
     - can_publish

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DestinationAccountItemsSchema | GetPublicationsDestinationsAccountsResponseDefault]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
    | None
):
    """Returns the destination accounts the caller is allowed to publish to


    Required roles:
     - can_publish

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DestinationAccountItemsSchema | GetPublicationsDestinationsAccountsResponseDefault
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
]:
    """Returns the destination accounts the caller is allowed to publish to


    Required roles:
     - can_publish

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DestinationAccountItemsSchema | GetPublicationsDestinationsAccountsResponseDefault]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | DestinationAccountItemsSchema
    | GetPublicationsDestinationsAccountsResponseDefault
    | None
):
    """Returns the destination accounts the caller is allowed to publish to


    Required roles:
     - can_publish

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DestinationAccountItemsSchema | GetPublicationsDestinationsAccountsResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
