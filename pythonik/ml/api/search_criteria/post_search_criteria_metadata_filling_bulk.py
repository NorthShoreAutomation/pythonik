from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_search_criteria_metadata_filling_bulk_response_default import (
    PostSearchCriteriaMetadataFillingBulkResponseDefault,
)
from ...models.search_bulk_metadata_filling_schema import (
    SearchBulkMetadataFillingSchema,
)
from ...types import Response


def _get_kwargs(
    *,
    body: SearchBulkMetadataFillingSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/search_criteria/metadata_filling/bulk/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSearchCriteriaMetadataFillingBulkResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    response_default = PostSearchCriteriaMetadataFillingBulkResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSearchCriteriaMetadataFillingBulkResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkMetadataFillingSchema,
) -> Response[Any | PostSearchCriteriaMetadataFillingBulkResponseDefault]:
    """Run bulk AI metadata filling for the results of a search


    Required roles:
     - can_search
    - can_trigger_metadata_ai_filling
    - can_write_metadata_values

    Args:
        body (SearchBulkMetadataFillingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaMetadataFillingBulkResponseDefault]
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
    body: SearchBulkMetadataFillingSchema,
) -> Any | PostSearchCriteriaMetadataFillingBulkResponseDefault | None:
    """Run bulk AI metadata filling for the results of a search


    Required roles:
     - can_search
    - can_trigger_metadata_ai_filling
    - can_write_metadata_values

    Args:
        body (SearchBulkMetadataFillingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaMetadataFillingBulkResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkMetadataFillingSchema,
) -> Response[Any | PostSearchCriteriaMetadataFillingBulkResponseDefault]:
    """Run bulk AI metadata filling for the results of a search


    Required roles:
     - can_search
    - can_trigger_metadata_ai_filling
    - can_write_metadata_values

    Args:
        body (SearchBulkMetadataFillingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSearchCriteriaMetadataFillingBulkResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SearchBulkMetadataFillingSchema,
) -> Any | PostSearchCriteriaMetadataFillingBulkResponseDefault | None:
    """Run bulk AI metadata filling for the results of a search


    Required roles:
     - can_search
    - can_trigger_metadata_ai_filling
    - can_write_metadata_values

    Args:
        body (SearchBulkMetadataFillingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSearchCriteriaMetadataFillingBulkResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
