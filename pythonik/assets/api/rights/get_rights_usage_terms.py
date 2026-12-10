from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_rights_usage_terms_response_default import (
    GetRightsUsageTermsResponseDefault,
)
from ...models.rights_usage_terms_schema import RightsUsageTermsSchema
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/rights/usage_terms/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema:
    if response.status_code == 200:
        response_200 = RightsUsageTermsSchema.from_dict(response.json())

        return response_200

    response_default = GetRightsUsageTermsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema]:
    """Returns the usage term options. Deleted ones are left out.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema | None:
    """Returns the usage term options. Deleted ones are left out.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema]:
    """Returns the usage term options. Deleted ones are left out.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema | None:
    """Returns the usage term options. Deleted ones are left out.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetRightsUsageTermsResponseDefault | RightsUsageTermsSchema
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
