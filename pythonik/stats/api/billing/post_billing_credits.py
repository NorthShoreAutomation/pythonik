from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.billing_credits_schema import BillingCreditsSchema
from ...models.post_billing_credits_response_default import (
    PostBillingCreditsResponseDefault,
)
from ...types import Response


def _get_kwargs(
    *,
    body: BillingCreditsSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/billing/credits/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BillingCreditsSchema | PostBillingCreditsResponseDefault:
    if response.status_code == 200:
        response_200 = BillingCreditsSchema.from_dict(response.json())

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

    if response.status_code == 408:
        response_408 = cast(Any, None)
        return response_408

    response_default = PostBillingCreditsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | BillingCreditsSchema | PostBillingCreditsResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BillingCreditsSchema,
) -> Response[Any | BillingCreditsSchema | PostBillingCreditsResponseDefault]:
    """Add credits to an account


    Required roles:
     - can_write_billing

    Args:
        body (BillingCreditsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingCreditsSchema | PostBillingCreditsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BillingCreditsSchema,
) -> Any | BillingCreditsSchema | PostBillingCreditsResponseDefault | None:
    """Add credits to an account


    Required roles:
     - can_write_billing

    Args:
        body (BillingCreditsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingCreditsSchema | PostBillingCreditsResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BillingCreditsSchema,
) -> Response[Any | BillingCreditsSchema | PostBillingCreditsResponseDefault]:
    """Add credits to an account


    Required roles:
     - can_write_billing

    Args:
        body (BillingCreditsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingCreditsSchema | PostBillingCreditsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BillingCreditsSchema,
) -> Any | BillingCreditsSchema | PostBillingCreditsResponseDefault | None:
    """Add credits to an account


    Required roles:
     - can_write_billing

    Args:
        body (BillingCreditsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingCreditsSchema | PostBillingCreditsResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
