from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.prometheus_labels_response import PrometheusLabelsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["match[]"] = match

    params["start"] = start

    params["end"] = end

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/prometheus/api/v1/labels",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PrometheusLabelsResponse | None:
    if response.status_code == 200:
        response_200 = PrometheusLabelsResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | PrometheusLabelsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusLabelsResponse]:
    """Label names

     Prometheus `/api/v1/labels`, scoped to the caller's domain. With no `match[]` a bare domain selector
    is used, so only the caller's own labels are returned.

    Example: `match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusLabelsResponse]
    """

    kwargs = _get_kwargs(
        match=match,
        start=start,
        end=end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusLabelsResponse | None:
    """Label names

     Prometheus `/api/v1/labels`, scoped to the caller's domain. With no `match[]` a bare domain selector
    is used, so only the caller's own labels are returned.

    Example: `match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusLabelsResponse
    """

    return sync_detailed(
        client=client,
        match=match,
        start=start,
        end=end,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusLabelsResponse]:
    """Label names

     Prometheus `/api/v1/labels`, scoped to the caller's domain. With no `match[]` a bare domain selector
    is used, so only the caller's own labels are returned.

    Example: `match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusLabelsResponse]
    """

    kwargs = _get_kwargs(
        match=match,
        start=start,
        end=end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusLabelsResponse | None:
    """Label names

     Prometheus `/api/v1/labels`, scoped to the caller's domain. With no `match[]` a bare domain selector
    is used, so only the caller's own labels are returned.

    Example: `match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusLabelsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            match=match,
            start=start,
            end=end,
        )
    ).parsed
