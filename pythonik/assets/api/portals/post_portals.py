from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.portal_create_schema import PortalCreateSchema
from ...models.portal_schema import PortalSchema
from ...models.post_portals_response_default import PostPortalsResponseDefault
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PortalCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["apply_default_acls"] = apply_default_acls

    params["index_immediately"] = index_immediately

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/portals/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PortalSchema | PostPortalsResponseDefault:
    if response.status_code == 201:
        response_201 = PortalSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 402:
        response_402 = cast(Any, None)
        return response_402

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    response_default = PostPortalsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PortalSchema | PostPortalsResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PortalCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PortalSchema | PostPortalsResponseDefault]:
    """Create a new portal


    Required roles:
     - can_create_portals

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PortalCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalSchema | PostPortalsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PortalCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PortalSchema | PostPortalsResponseDefault | None:
    """Create a new portal


    Required roles:
     - can_create_portals

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PortalCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalSchema | PostPortalsResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PortalCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PortalSchema | PostPortalsResponseDefault]:
    """Create a new portal


    Required roles:
     - can_create_portals

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PortalCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PortalSchema | PostPortalsResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        apply_default_acls=apply_default_acls,
        index_immediately=index_immediately,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PortalCreateSchema,
    apply_default_acls: bool | Unset = UNSET,
    index_immediately: bool | Unset = UNSET,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PortalSchema | PostPortalsResponseDefault | None:
    """Create a new portal


    Required roles:
     - can_create_portals

    Args:
        apply_default_acls (bool | Unset):
        index_immediately (bool | Unset):
        low_priority_indexing (bool | Unset):
        body (PortalCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PortalSchema | PostPortalsResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            apply_default_acls=apply_default_acls,
            index_immediately=index_immediately,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
