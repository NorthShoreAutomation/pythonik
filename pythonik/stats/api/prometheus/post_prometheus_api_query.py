from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.prometheus_instant_query_response import PrometheusInstantQueryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str,
    time: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["time"] = time

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/prometheus/api/v1/query",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PrometheusInstantQueryResponse | None:
    if response.status_code == 200:
        response_200 = PrometheusInstantQueryResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | PrometheusInstantQueryResponse]:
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
    time: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusInstantQueryResponse]:
    """Instant query

     Prometheus `/api/v1/query`, scoped to the caller's domain.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusInstantQueryResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        time=time,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    time: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusInstantQueryResponse | None:
    """Instant query

     Prometheus `/api/v1/query`, scoped to the caller's domain.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusInstantQueryResponse
    """

    return sync_detailed(
        client=client,
        query=query,
        time=time,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    time: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusInstantQueryResponse]:
    """Instant query

     Prometheus `/api/v1/query`, scoped to the caller's domain.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusInstantQueryResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        time=time,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    time: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusInstantQueryResponse | None:
    """Instant query

     Prometheus `/api/v1/query`, scoped to the caller's domain.

    Example: `query=sum by (asset_type) (iconik_assets_total)`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusInstantQueryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            time=time,
        )
    ).parsed
