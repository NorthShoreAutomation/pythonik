from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_criteria_transcribe_bulk_response_default import (
    PostSearchCriteriaTranscribeBulkResponseDefault,
)
from ...models.search_bulk_transcribe_schema import SearchBulkTranscribeSchema
from ...types import Response


def _get_kwargs(
    *,
    body: SearchBulkTranscribeSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search_criteria/transcribe/bulk/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchCriteriaTranscribeBulkResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostSearchCriteriaTranscribeBulkResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchCriteriaTranscribeBulkResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkTranscribeSchema,
) -> Response[Any | PostSearchCriteriaTranscribeBulkResponseDefault]:
    """Start a job that sends the assets matching a search to transcription service


    Required roles:
     - can_transcribe_content
    - can_search

    Args:
        body (SearchBulkTranscribeSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaTranscribeBulkResponseDefault]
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
    body: SearchBulkTranscribeSchema,
) -> Any | PostSearchCriteriaTranscribeBulkResponseDefault | None:
    """Start a job that sends the assets matching a search to transcription service


    Required roles:
     - can_transcribe_content
    - can_search

    Args:
        body (SearchBulkTranscribeSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaTranscribeBulkResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkTranscribeSchema,
) -> Response[Any | PostSearchCriteriaTranscribeBulkResponseDefault]:
    """Start a job that sends the assets matching a search to transcription service


    Required roles:
     - can_transcribe_content
    - can_search

    Args:
        body (SearchBulkTranscribeSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaTranscribeBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkTranscribeSchema,
) -> Any | PostSearchCriteriaTranscribeBulkResponseDefault | None:
    """Start a job that sends the assets matching a search to transcription service


    Required roles:
     - can_transcribe_content
    - can_search

    Args:
        body (SearchBulkTranscribeSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaTranscribeBulkResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
