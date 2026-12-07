from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_publications_drafts_by_draft_id_response_default import (
    GetPublicationsDraftsByDraftIdResponseDefault,
)
from ...models.publication_draft_object_schema import PublicationDraftObjectSchema
from ...types import Response


def _get_kwargs(
    draft_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/publications/drafts/{draft_id}/".format(
            draft_id=quote(str(draft_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema:
    if response.status_code == 200:
        response_200 = PublicationDraftObjectSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = GetPublicationsDraftsByDraftIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema
]:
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
) -> Response[
    Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema
]:
    """⚠️ Beta: Returns a single publication draft


    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema]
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
) -> (
    Any
    | GetPublicationsDraftsByDraftIdResponseDefault
    | PublicationDraftObjectSchema
    | None
):
    """⚠️ Beta: Returns a single publication draft


    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema
    """

    return sync_detailed(
        draft_id=draft_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema
]:
    """⚠️ Beta: Returns a single publication draft


    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema]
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
) -> (
    Any
    | GetPublicationsDraftsByDraftIdResponseDefault
    | PublicationDraftObjectSchema
    | None
):
    """⚠️ Beta: Returns a single publication draft


    Required roles:
     - can_publish

    Args:
        draft_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetPublicationsDraftsByDraftIdResponseDefault | PublicationDraftObjectSchema
    """

    return (
        await asyncio_detailed(
            draft_id=draft_id,
            client=client,
        )
    ).parsed
