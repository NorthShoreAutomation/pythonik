from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_criteria_delete_queue_bulk_response_default import (
    PostSearchCriteriaDeleteQueueBulkResponseDefault,
)
from ...models.search_bulk_delete_schema import SearchBulkDeleteSchema
from ...types import Response


def _get_kwargs(
    *,
    body: SearchBulkDeleteSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search_criteria/delete_queue/bulk/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchCriteriaDeleteQueueBulkResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    response_default = PostSearchCriteriaDeleteQueueBulkResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchCriteriaDeleteQueueBulkResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkDeleteSchema,
) -> Response[Any | PostSearchCriteriaDeleteQueueBulkResponseDefault]:
    """Bulk delete the results of a search


    Required roles:
     - can_search
    - can_delete_assets

    Args:
        body (SearchBulkDeleteSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaDeleteQueueBulkResponseDefault]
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
    body: SearchBulkDeleteSchema,
) -> Any | PostSearchCriteriaDeleteQueueBulkResponseDefault | None:
    """Bulk delete the results of a search


    Required roles:
     - can_search
    - can_delete_assets

    Args:
        body (SearchBulkDeleteSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaDeleteQueueBulkResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkDeleteSchema,
) -> Response[Any | PostSearchCriteriaDeleteQueueBulkResponseDefault]:
    """Bulk delete the results of a search


    Required roles:
     - can_search
    - can_delete_assets

    Args:
        body (SearchBulkDeleteSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaDeleteQueueBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkDeleteSchema,
) -> Any | PostSearchCriteriaDeleteQueueBulkResponseDefault | None:
    """Bulk delete the results of a search


    Required roles:
     - can_search
    - can_delete_assets

    Args:
        body (SearchBulkDeleteSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaDeleteQueueBulkResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
