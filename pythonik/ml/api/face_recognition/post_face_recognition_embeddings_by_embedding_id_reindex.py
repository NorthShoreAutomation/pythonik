from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_face_recognition_embeddings_by_embedding_id_reindex_response_default import (
    PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault,
)
from ...models.reindex_embedding_schema import ReindexEmbeddingSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    embedding_id: str,
    *,
    body: ReindexEmbeddingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/face_recognition/embeddings/{embedding_id}/reindex/".format(
            embedding_id=quote(str(embedding_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    embedding_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexEmbeddingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault]:
    """Reindex embedding


    Required roles:
     - can_reindex_person

    Args:
        embedding_id (str):
        low_priority_indexing (bool | Unset):
        body (ReindexEmbeddingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        embedding_id=embedding_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    embedding_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexEmbeddingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault | None:
    """Reindex embedding


    Required roles:
     - can_reindex_person

    Args:
        embedding_id (str):
        low_priority_indexing (bool | Unset):
        body (ReindexEmbeddingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault
    """

    return sync_detailed(
        embedding_id=embedding_id,
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    embedding_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexEmbeddingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault]:
    """Reindex embedding


    Required roles:
     - can_reindex_person

    Args:
        embedding_id (str):
        low_priority_indexing (bool | Unset):
        body (ReindexEmbeddingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        embedding_id=embedding_id,
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    embedding_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexEmbeddingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault | None:
    """Reindex embedding


    Required roles:
     - can_reindex_person

    Args:
        embedding_id (str):
        low_priority_indexing (bool | Unset):
        body (ReindexEmbeddingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostFaceRecognitionEmbeddingsByEmbeddingIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            embedding_id=embedding_id,
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
