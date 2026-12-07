from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.prometheus_format_query_response import PrometheusFormatQueryResponse
from ...types import UNSET, Response


def _get_kwargs(
    *,
    query: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/prometheus/api/v1/format_query",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PrometheusFormatQueryResponse | None:
    if response.status_code == 200:
        response_200 = PrometheusFormatQueryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | PrometheusFormatQueryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
) -> Response[HTTPValidationError | PrometheusFormatQueryResponse]:
    """Pretty-print a PromQL expression

     Prometheus `/api/v1/format_query`. Validates and formats the expression; it reads no series data.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusFormatQueryResponse]
    """

    kwargs = _get_kwargs(
        query=query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str,
) -> HTTPValidationError | PrometheusFormatQueryResponse | None:
    """Pretty-print a PromQL expression

     Prometheus `/api/v1/format_query`. Validates and formats the expression; it reads no series data.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusFormatQueryResponse
    """

    return sync_detailed(
        client=client,
        query=query,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
) -> Response[HTTPValidationError | PrometheusFormatQueryResponse]:
    """Pretty-print a PromQL expression

     Prometheus `/api/v1/format_query`. Validates and formats the expression; it reads no series data.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusFormatQueryResponse]
    """

    kwargs = _get_kwargs(
        query=query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,
) -> HTTPValidationError | PrometheusFormatQueryResponse | None:
    """Pretty-print a PromQL expression

     Prometheus `/api/v1/format_query`. Validates and formats the expression; it reads no series data.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusFormatQueryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
        )
    ).parsed
