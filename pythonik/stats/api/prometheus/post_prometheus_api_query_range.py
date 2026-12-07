from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.prometheus_query_range_response import PrometheusQueryRangeResponse
from ...types import UNSET, Response


def _get_kwargs(
    *,
    query: str,
    start: str,
    end: str,
    step: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["start"] = start

    params["end"] = end

    params["step"] = step

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/prometheus/api/v1/query_range",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PrometheusQueryRangeResponse | None:
    if response.status_code == 200:
        response_200 = PrometheusQueryRangeResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | PrometheusQueryRangeResponse]:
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
    start: str,
    end: str,
    step: str,
) -> Response[HTTPValidationError | PrometheusQueryRangeResponse]:
    """Range query

     Prometheus `/api/v1/query_range`, scoped to the caller's domain. The number of points (`(end-
    start)/step`) and the lookback window are capped.

    Example: `query=sum(rate(iconik_assets_created_total[1d]))&step=1d`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        start (str):
        end (str):
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusQueryRangeResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        start=start,
        end=end,
        step=step,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    start: str,
    end: str,
    step: str,
) -> HTTPValidationError | PrometheusQueryRangeResponse | None:
    """Range query

     Prometheus `/api/v1/query_range`, scoped to the caller's domain. The number of points (`(end-
    start)/step`) and the lookback window are capped.

    Example: `query=sum(rate(iconik_assets_created_total[1d]))&step=1d`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        start (str):
        end (str):
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusQueryRangeResponse
    """

    return sync_detailed(
        client=client,
        query=query,
        start=start,
        end=end,
        step=step,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    start: str,
    end: str,
    step: str,
) -> Response[HTTPValidationError | PrometheusQueryRangeResponse]:
    """Range query

     Prometheus `/api/v1/query_range`, scoped to the caller's domain. The number of points (`(end-
    start)/step`) and the lookback window are capped.

    Example: `query=sum(rate(iconik_assets_created_total[1d]))&step=1d`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        start (str):
        end (str):
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusQueryRangeResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        start=start,
        end=end,
        step=step,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,
    start: str,
    end: str,
    step: str,
) -> HTTPValidationError | PrometheusQueryRangeResponse | None:
    """Range query

     Prometheus `/api/v1/query_range`, scoped to the caller's domain. The number of points (`(end-
    start)/step`) and the lookback window are capped.

    Example: `query=sum(rate(iconik_assets_created_total[1d]))&step=1d`

    Required roles:
    - can_read_insights

    Args:
        query (str):
        start (str):
        end (str):
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusQueryRangeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            start=start,
            end=end,
            step=step,
        )
    ).parsed
