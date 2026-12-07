from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_publications_drafts_response_default import (
    GetPublicationsDraftsResponseDefault,
)
from ...models.publication_draft_objects_schema import PublicationDraftObjectsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    asset_id: str | Unset = UNSET,
    clip_id: str | Unset = UNSET,
    created_by_user: str | Unset = UNSET,
    updated_by_user: str | Unset = UNSET,
    template_id: str | Unset = UNSET,
    destination_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
    date_created: str | Unset = UNSET,
    date_modified: str | Unset = UNSET,
    query: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["asset_id"] = asset_id

    params["clip_id"] = clip_id

    params["created_by_user"] = created_by_user

    params["updated_by_user"] = updated_by_user

    params["template_id"] = template_id

    params["destination_id"] = destination_id

    params["status"] = status

    params["date_created"] = date_created

    params["date_modified"] = date_modified

    params["query"] = query

    params["sort"] = sort

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/publications/drafts/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema:
    if response.status_code == 200:
        response_200 = PublicationDraftObjectsSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = GetPublicationsDraftsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str | Unset = UNSET,
    clip_id: str | Unset = UNSET,
    created_by_user: str | Unset = UNSET,
    updated_by_user: str | Unset = UNSET,
    template_id: str | Unset = UNSET,
    destination_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
    date_created: str | Unset = UNSET,
    date_modified: str | Unset = UNSET,
    query: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[
    Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema
]:
    """⚠️ Beta: Lists publication drafts, optionally filtered


    Required roles:
     - can_publish

    Args:
        asset_id (str | Unset):
        clip_id (str | Unset):
        created_by_user (str | Unset):
        updated_by_user (str | Unset):
        template_id (str | Unset):
        destination_id (str | Unset):
        status (str | Unset):
        date_created (str | Unset):
        date_modified (str | Unset):
        query (str | Unset):
        sort (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        clip_id=clip_id,
        created_by_user=created_by_user,
        updated_by_user=updated_by_user,
        template_id=template_id,
        destination_id=destination_id,
        status=status,
        date_created=date_created,
        date_modified=date_modified,
        query=query,
        sort=sort,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str | Unset = UNSET,
    clip_id: str | Unset = UNSET,
    created_by_user: str | Unset = UNSET,
    updated_by_user: str | Unset = UNSET,
    template_id: str | Unset = UNSET,
    destination_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
    date_created: str | Unset = UNSET,
    date_modified: str | Unset = UNSET,
    query: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema | None:
    """⚠️ Beta: Lists publication drafts, optionally filtered


    Required roles:
     - can_publish

    Args:
        asset_id (str | Unset):
        clip_id (str | Unset):
        created_by_user (str | Unset):
        updated_by_user (str | Unset):
        template_id (str | Unset):
        destination_id (str | Unset):
        status (str | Unset):
        date_created (str | Unset):
        date_modified (str | Unset):
        query (str | Unset):
        sort (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema
    """

    return sync_detailed(
        client=client,
        asset_id=asset_id,
        clip_id=clip_id,
        created_by_user=created_by_user,
        updated_by_user=updated_by_user,
        template_id=template_id,
        destination_id=destination_id,
        status=status,
        date_created=date_created,
        date_modified=date_modified,
        query=query,
        sort=sort,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str | Unset = UNSET,
    clip_id: str | Unset = UNSET,
    created_by_user: str | Unset = UNSET,
    updated_by_user: str | Unset = UNSET,
    template_id: str | Unset = UNSET,
    destination_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
    date_created: str | Unset = UNSET,
    date_modified: str | Unset = UNSET,
    query: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[
    Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema
]:
    """⚠️ Beta: Lists publication drafts, optionally filtered


    Required roles:
     - can_publish

    Args:
        asset_id (str | Unset):
        clip_id (str | Unset):
        created_by_user (str | Unset):
        updated_by_user (str | Unset):
        template_id (str | Unset):
        destination_id (str | Unset):
        status (str | Unset):
        date_created (str | Unset):
        date_modified (str | Unset):
        query (str | Unset):
        sort (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        clip_id=clip_id,
        created_by_user=created_by_user,
        updated_by_user=updated_by_user,
        template_id=template_id,
        destination_id=destination_id,
        status=status,
        date_created=date_created,
        date_modified=date_modified,
        query=query,
        sort=sort,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str | Unset = UNSET,
    clip_id: str | Unset = UNSET,
    created_by_user: str | Unset = UNSET,
    updated_by_user: str | Unset = UNSET,
    template_id: str | Unset = UNSET,
    destination_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
    date_created: str | Unset = UNSET,
    date_modified: str | Unset = UNSET,
    query: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema | None:
    """⚠️ Beta: Lists publication drafts, optionally filtered


    Required roles:
     - can_publish

    Args:
        asset_id (str | Unset):
        clip_id (str | Unset):
        created_by_user (str | Unset):
        updated_by_user (str | Unset):
        template_id (str | Unset):
        destination_id (str | Unset):
        status (str | Unset):
        date_created (str | Unset):
        date_modified (str | Unset):
        query (str | Unset):
        sort (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetPublicationsDraftsResponseDefault | PublicationDraftObjectsSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            asset_id=asset_id,
            clip_id=clip_id,
            created_by_user=created_by_user,
            updated_by_user=updated_by_user,
            template_id=template_id,
            destination_id=destination_id,
            status=status,
            date_created=date_created,
            date_modified=date_modified,
            query=query,
            sort=sort,
            page=page,
            per_page=per_page,
        )
    ).parsed
