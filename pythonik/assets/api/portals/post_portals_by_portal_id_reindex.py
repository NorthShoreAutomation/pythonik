from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_portals_by_portal_id_reindex_response_default import (
    PostPortalsByPortalIdReindexResponseDefault,
)
from ...models.reindex_portal_schema import ReindexPortalSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    portal_id: str,
    *,
    body: ReindexPortalSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/portals/{portal_id}/reindex/".format(
            portal_id=quote(str(portal_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostPortalsByPortalIdReindexResponseDefault:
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

    response_default = PostPortalsByPortalIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostPortalsByPortalIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    portal_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPortalSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPortalsByPortalIdReindexResponseDefault]:
    """Reindex the portal


    Required roles:
     - can_reindex_portals

    Args:
        portal_id (str):
        index_immediately (bool | Unset):
        body (ReindexPortalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPortalsByPortalIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        portal_id=portal_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    portal_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPortalSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPortalsByPortalIdReindexResponseDefault | None:
    """Reindex the portal


    Required roles:
     - can_reindex_portals

    Args:
        portal_id (str):
        index_immediately (bool | Unset):
        body (ReindexPortalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPortalsByPortalIdReindexResponseDefault
    """

    return sync_detailed(
        portal_id=portal_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    portal_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPortalSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostPortalsByPortalIdReindexResponseDefault]:
    """Reindex the portal


    Required roles:
     - can_reindex_portals

    Args:
        portal_id (str):
        index_immediately (bool | Unset):
        body (ReindexPortalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostPortalsByPortalIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        portal_id=portal_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    portal_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexPortalSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostPortalsByPortalIdReindexResponseDefault | None:
    """Reindex the portal


    Required roles:
     - can_reindex_portals

    Args:
        portal_id (str):
        index_immediately (bool | Unset):
        body (ReindexPortalSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostPortalsByPortalIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            portal_id=portal_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
