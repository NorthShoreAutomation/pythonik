from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bulk_index_assets_schema import BulkIndexAssetsSchema
from ...models.bulk_index_queued_schema import BulkIndexQueuedSchema
from ...models.error_response import ErrorResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    backend_id: str,
    *,
    body: BulkIndexAssetsSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/search_backends/{backend_id}/assets/bulk/index/".format(
            backend_id=quote(str(backend_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError | None:
    if response.status_code == 202:
        response_202 = BulkIndexQueuedSchema.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    backend_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkIndexAssetsSchema,
) -> Response[BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError]:
    """Index assets on a configured search backend

     Required roles:
    - can_trigger_search_backend_indexing

    Args:
        backend_id (str):
        body (BulkIndexAssetsSchema): POST body of the assets bulk route.

            A direct call has no ``parent_job_id`` and 1..100 objects. A call carrying
            the ``parent_job_id`` of a collection's job is iconik_assets posting a chunk
            of the walk: 0..100 objects.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        backend_id=backend_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    backend_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkIndexAssetsSchema,
) -> BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError | None:
    """Index assets on a configured search backend

     Required roles:
    - can_trigger_search_backend_indexing

    Args:
        backend_id (str):
        body (BulkIndexAssetsSchema): POST body of the assets bulk route.

            A direct call has no ``parent_job_id`` and 1..100 objects. A call carrying
            the ``parent_job_id`` of a collection's job is iconik_assets posting a chunk
            of the walk: 0..100 objects.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError
    """

    return sync_detailed(
        backend_id=backend_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    backend_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkIndexAssetsSchema,
) -> Response[BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError]:
    """Index assets on a configured search backend

     Required roles:
    - can_trigger_search_backend_indexing

    Args:
        backend_id (str):
        body (BulkIndexAssetsSchema): POST body of the assets bulk route.

            A direct call has no ``parent_job_id`` and 1..100 objects. A call carrying
            the ``parent_job_id`` of a collection's job is iconik_assets posting a chunk
            of the walk: 0..100 objects.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        backend_id=backend_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    backend_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BulkIndexAssetsSchema,
) -> BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError | None:
    """Index assets on a configured search backend

     Required roles:
    - can_trigger_search_backend_indexing

    Args:
        backend_id (str):
        body (BulkIndexAssetsSchema): POST body of the assets bulk route.

            A direct call has no ``parent_job_id`` and 1..100 objects. A call carrying
            the ``parent_job_id`` of a collection's job is iconik_assets posting a chunk
            of the walk: 0..100 objects.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkIndexQueuedSchema | ErrorResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            backend_id=backend_id,
            client=client,
            body=body,
        )
    ).parsed
