from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_criteria_approvals_bulk_remove_response_default import (
    PostSearchCriteriaApprovalsBulkRemoveResponseDefault,
)
from ...models.search_bulk_remove_approval_schema import SearchBulkRemoveApprovalSchema
from ...types import Response


def _get_kwargs(
    *,
    body: SearchBulkRemoveApprovalSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search_criteria/approvals/bulk_remove/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostSearchCriteriaApprovalsBulkRemoveResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkRemoveApprovalSchema,
) -> Response[Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault]:
    """Create a job for bulk approval status removal of the results of a search


    Required roles:
     - can_search
    - can_write_approval_status_in_bulk

    Args:
        body (SearchBulkRemoveApprovalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault]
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
    body: SearchBulkRemoveApprovalSchema,
) -> Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault | None:
    """Create a job for bulk approval status removal of the results of a search


    Required roles:
     - can_search
    - can_write_approval_status_in_bulk

    Args:
        body (SearchBulkRemoveApprovalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkRemoveApprovalSchema,
) -> Response[Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault]:
    """Create a job for bulk approval status removal of the results of a search


    Required roles:
     - can_search
    - can_write_approval_status_in_bulk

    Args:
        body (SearchBulkRemoveApprovalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkRemoveApprovalSchema,
) -> Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault | None:
    """Create a job for bulk approval status removal of the results of a search


    Required roles:
     - can_search
    - can_write_approval_status_in_bulk

    Args:
        body (SearchBulkRemoveApprovalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaApprovalsBulkRemoveResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
