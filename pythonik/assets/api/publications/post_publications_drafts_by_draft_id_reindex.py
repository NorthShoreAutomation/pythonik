from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_publications_drafts_by_draft_id_reindex_response_default import (
    PostPublicationsDraftsByDraftIdReindexResponseDefault,
)
from ...models.reindex_publication_draft_schema import ReindexPublicationDraftSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    draft_id: str,
    *,
    body: ReindexPublicationDraftSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/publications/drafts/{draft_id}/reindex/".format(
            draft_id=quote(str(draft_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostPublicationsDraftsByDraftIdReindexResponseDefault:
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

    response_default = PostPublicationsDraftsByDraftIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostPublicationsDraftsByDraftIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPublicationDraftSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPublicationsDraftsByDraftIdReindexResponseDefault]:
    """Reindex a publication draft (also the cross-datacenter reindex target)


    Required roles:
     - can_reindex_assets

    Args:
        draft_id (str):
        index_immediately (bool | Unset):
        body (ReindexPublicationDraftSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPublicationsDraftsByDraftIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPublicationDraftSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPublicationsDraftsByDraftIdReindexResponseDefault | None:
    """Reindex a publication draft (also the cross-datacenter reindex target)


    Required roles:
     - can_reindex_assets

    Args:
        draft_id (str):
        index_immediately (bool | Unset):
        body (ReindexPublicationDraftSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPublicationsDraftsByDraftIdReindexResponseDefault
    """

    return sync_detailed(
        draft_id=draft_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPublicationDraftSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPublicationsDraftsByDraftIdReindexResponseDefault]:
    """Reindex a publication draft (also the cross-datacenter reindex target)


    Required roles:
     - can_reindex_assets

    Args:
        draft_id (str):
        index_immediately (bool | Unset):
        body (ReindexPublicationDraftSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPublicationsDraftsByDraftIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPublicationDraftSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPublicationsDraftsByDraftIdReindexResponseDefault | None:
    """Reindex a publication draft (also the cross-datacenter reindex target)


    Required roles:
     - can_reindex_assets

    Args:
        draft_id (str):
        index_immediately (bool | Unset):
        body (ReindexPublicationDraftSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPublicationsDraftsByDraftIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            draft_id=draft_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
