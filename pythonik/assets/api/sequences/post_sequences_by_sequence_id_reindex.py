from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_sequences_by_sequence_id_reindex_response_default import (
    PostSequencesBySequenceIdReindexResponseDefault,
)
from ...models.reindex_sequence_schema import ReindexSequenceSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sequence_id: str,
    *,
    body: ReindexSequenceSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sequences/{sequence_id}/reindex/".format(
            sequence_id=quote(str(sequence_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostSequencesBySequenceIdReindexResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PostSequencesBySequenceIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostSequencesBySequenceIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sequence_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexSequenceSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSequencesBySequenceIdReindexResponseDefault]:
    """Reindex the sequence


    Required roles:
     - can_reindex_sequences

    Args:
        sequence_id (str):
        index_immediately (bool | Unset):
        body (ReindexSequenceSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSequencesBySequenceIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        sequence_id=sequence_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sequence_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexSequenceSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSequencesBySequenceIdReindexResponseDefault | None:
    """Reindex the sequence


    Required roles:
     - can_reindex_sequences

    Args:
        sequence_id (str):
        index_immediately (bool | Unset):
        body (ReindexSequenceSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSequencesBySequenceIdReindexResponseDefault
    """

    return sync_detailed(
        sequence_id=sequence_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    sequence_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexSequenceSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostSequencesBySequenceIdReindexResponseDefault]:
    """Reindex the sequence


    Required roles:
     - can_reindex_sequences

    Args:
        sequence_id (str):
        index_immediately (bool | Unset):
        body (ReindexSequenceSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostSequencesBySequenceIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        sequence_id=sequence_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sequence_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexSequenceSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostSequencesBySequenceIdReindexResponseDefault | None:
    """Reindex the sequence


    Required roles:
     - can_reindex_sequences

    Args:
        sequence_id (str):
        index_immediately (bool | Unset):
        body (ReindexSequenceSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostSequencesBySequenceIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            sequence_id=sequence_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
