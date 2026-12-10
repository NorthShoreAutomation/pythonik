from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_by_object_type_by_object_id_shares_by_share_id_users_response_default import (
    PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault,
)
from ...models.share_user_schema import ShareUserSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    object_type: str,
    object_id: str,
    share_id: str,
    *,
    body: ShareUserSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{object_type}/{object_id}/shares/{share_id}/users/".format(
            object_type=quote(str(object_type), safe=""),
            object_id=quote(str(object_id), safe=""),
            share_id=quote(str(share_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
):
    if response.status_code == 200:
        response_200 = ShareUserSchema.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ShareUserSchema.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    object_type: str,
    object_id: str,
    share_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareUserSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
]:
    """Add a new share_user to a share


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        share_id (str):
        index_immediately (bool | Unset):
        body (ShareUserSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault | ShareUserSchema]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        share_id=share_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    object_type: str,
    object_id: str,
    share_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareUserSchema,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
    | None
):
    """Add a new share_user to a share


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        share_id (str):
        index_immediately (bool | Unset):
        body (ShareUserSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault | ShareUserSchema
    """

    return sync_detailed(
        object_type=object_type,
        object_id=object_id,
        share_id=share_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    object_type: str,
    object_id: str,
    share_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareUserSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
]:
    """Add a new share_user to a share


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        share_id (str):
        index_immediately (bool | Unset):
        body (ShareUserSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault | ShareUserSchema]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        share_id=share_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    object_type: str,
    object_id: str,
    share_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareUserSchema,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault
    | ShareUserSchema
    | None
):
    """Add a new share_user to a share


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        share_id (str):
        index_immediately (bool | Unset):
        body (ShareUserSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostByObjectTypeByObjectIdSharesByShareIdUsersResponseDefault | ShareUserSchema
    """

    return (
        await asyncio_detailed(
            object_type=object_type,
            object_id=object_id,
            share_id=share_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
