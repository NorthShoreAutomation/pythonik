from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_publications_drafts_sync_by_draft_id_response_default import (
    DeletePublicationsDraftsSyncByDraftIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    draft_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/publications/drafts/sync/{draft_id}/".format(
            draft_id=quote(str(draft_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    response_default = DeletePublicationsDraftsSyncByDraftIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault]:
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
) -> Response[Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault]:
    """⚠️ Beta: Delete a draft from iconik's mirror (pushed by the publishing backend on clip deletion)

     <br/>Soft-deletes the mirror row only. Never calls the publishing backend — the clip is already
    gone<br/>on its side, so calling back would create a loop.<br/>Soft-deletes the mirror row only.
    Never calls the publishing backend — the clip is already gone<br/>on its side, so calling back would
    create a loop.
    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault | None:
    """⚠️ Beta: Delete a draft from iconik's mirror (pushed by the publishing backend on clip deletion)

     <br/>Soft-deletes the mirror row only. Never calls the publishing backend — the clip is already
    gone<br/>on its side, so calling back would create a loop.<br/>Soft-deletes the mirror row only.
    Never calls the publishing backend — the clip is already gone<br/>on its side, so calling back would
    create a loop.
    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault
    """

    return sync_detailed(
        draft_id=draft_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault]:
    """⚠️ Beta: Delete a draft from iconik's mirror (pushed by the publishing backend on clip deletion)

     <br/>Soft-deletes the mirror row only. Never calls the publishing backend — the clip is already
    gone<br/>on its side, so calling back would create a loop.<br/>Soft-deletes the mirror row only.
    Never calls the publishing backend — the clip is already gone<br/>on its side, so calling back would
    create a loop.
    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault | None:
    """⚠️ Beta: Delete a draft from iconik's mirror (pushed by the publishing backend on clip deletion)

     <br/>Soft-deletes the mirror row only. Never calls the publishing backend — the clip is already
    gone<br/>on its side, so calling back would create a loop.<br/>Soft-deletes the mirror row only.
    Never calls the publishing backend — the clip is already gone<br/>on its side, so calling back would
    create a loop.
    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeletePublicationsDraftsSyncByDraftIdResponseDefault
    """

    return (
        await asyncio_detailed(
            draft_id=draft_id,
            client=client,
        )
    ).parsed
