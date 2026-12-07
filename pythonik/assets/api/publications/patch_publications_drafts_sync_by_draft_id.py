from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.patch_publications_drafts_sync_by_draft_id_response_default import (
    PatchPublicationsDraftsSyncByDraftIdResponseDefault,
)
from ...models.publication_draft_object_schema import PublicationDraftObjectSchema
from ...models.publication_draft_sync_update_schema import (
    PublicationDraftSyncUpdateSchema,
)
from ...types import Response


def _get_kwargs(
    draft_id: str,
    *,
    body: PublicationDraftSyncUpdateSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/publications/drafts/sync/{draft_id}/".format(
            draft_id=quote(str(draft_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
):
    if response.status_code == 200:
        response_200 = PublicationDraftObjectSchema.from_dict(response.json())

        return response_200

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

    response_default = PatchPublicationsDraftsSyncByDraftIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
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
    body: PublicationDraftSyncUpdateSchema,
) -> Response[
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
]:
    """⚠️ Beta: Apply a partial update to a draft in iconik's mirror (pushed by the publishing backend)


    Required roles:
     - can_publish

    Args:
        draft_id (str):
        body (PublicationDraftSyncUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchPublicationsDraftsSyncByDraftIdResponseDefault | PublicationDraftObjectSchema]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PublicationDraftSyncUpdateSchema,
) -> (
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
    | None
):
    """⚠️ Beta: Apply a partial update to a draft in iconik's mirror (pushed by the publishing backend)


    Required roles:
     - can_publish

    Args:
        draft_id (str):
        body (PublicationDraftSyncUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchPublicationsDraftsSyncByDraftIdResponseDefault | PublicationDraftObjectSchema
    """

    return sync_detailed(
        draft_id=draft_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PublicationDraftSyncUpdateSchema,
) -> Response[
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
]:
    """⚠️ Beta: Apply a partial update to a draft in iconik's mirror (pushed by the publishing backend)


    Required roles:
     - can_publish

    Args:
        draft_id (str):
        body (PublicationDraftSyncUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchPublicationsDraftsSyncByDraftIdResponseDefault | PublicationDraftObjectSchema]
    """

    kwargs = _get_kwargs(
        draft_id=draft_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    draft_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PublicationDraftSyncUpdateSchema,
) -> (
    Any
    | PatchPublicationsDraftsSyncByDraftIdResponseDefault
    | PublicationDraftObjectSchema
    | None
):
    """⚠️ Beta: Apply a partial update to a draft in iconik's mirror (pushed by the publishing backend)


    Required roles:
     - can_publish

    Args:
        draft_id (str):
        body (PublicationDraftSyncUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchPublicationsDraftsSyncByDraftIdResponseDefault | PublicationDraftObjectSchema
    """

    return (
        await asyncio_detailed(
            draft_id=draft_id,
            client=client,
            body=body,
        )
    ).parsed
