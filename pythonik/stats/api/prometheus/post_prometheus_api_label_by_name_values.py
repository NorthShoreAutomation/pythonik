from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.prometheus_label_values_response import PrometheusLabelValuesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    name: str,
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
        "url": "/v2/prometheus/api/v1/label/{name}/values".format(
            name=quote(str(name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PrometheusLabelValuesResponse | None:
    if response.status_code == 200:
        response_200 = PrometheusLabelValuesResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | PrometheusLabelValuesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusLabelValuesResponse]:
    """Values of one label

     Prometheus `/api/v1/label/<name>/values`, scoped to the caller's domain.

    Example: `/api/v1/label/asset_type/values?match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        name (str):
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusLabelValuesResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        match=match,
        start=start,
        end=end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusLabelValuesResponse | None:
    """Values of one label

     Prometheus `/api/v1/label/<name>/values`, scoped to the caller's domain.

    Example: `/api/v1/label/asset_type/values?match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        name (str):
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusLabelValuesResponse
    """

    return sync_detailed(
        name=name,
        client=client,
        match=match,
        start=start,
        end=end,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[HTTPValidationError | PrometheusLabelValuesResponse]:
    """Values of one label

     Prometheus `/api/v1/label/<name>/values`, scoped to the caller's domain.

    Example: `/api/v1/label/asset_type/values?match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        name (str):
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PrometheusLabelValuesResponse]
    """

    kwargs = _get_kwargs(
        name=name,
        match=match,
        start=start,
        end=end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    match: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> HTTPValidationError | PrometheusLabelValuesResponse | None:
    """Values of one label

     Prometheus `/api/v1/label/<name>/values`, scoped to the caller's domain.

    Example: `/api/v1/label/asset_type/values?match[]=iconik_assets_total`

    Required roles:
    - can_read_insights

    Args:
        name (str):
        match (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PrometheusLabelValuesResponse
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            match=match,
            start=start,
            end=end,
        )
    ).parsed
