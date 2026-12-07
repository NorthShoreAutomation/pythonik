from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_role_groups_by_group_id_users_by_user_id_response_default import (
    PostRoleGroupsByGroupIdUsersByUserIdResponseDefault,
)
from ...models.user_with_separated_groups_schema import UserWithSeparatedGroupsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    group_id: str,
    user_id: str,
    *,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/role_groups/{group_id}/users/{user_id}/".format(
            group_id=quote(str(group_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
):
    if response.status_code == 201:
        response_201 = UserWithSeparatedGroupsSchema.from_dict(response.json())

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

    response_default = PostRoleGroupsByGroupIdUsersByUserIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
]:
    """Add user into a role group


    Required roles:
     - can_write_role_groups

    Args:
        group_id (str):
        user_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault | UserWithSeparatedGroupsSchema]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        user_id=user_id,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
    | None
):
    """Add user into a role group


    Required roles:
     - can_write_role_groups

    Args:
        group_id (str):
        user_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault | UserWithSeparatedGroupsSchema
    """

    return sync_detailed(
        group_id=group_id,
        user_id=user_id,
        client=client,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> Response[
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
]:
    """Add user into a role group


    Required roles:
     - can_write_role_groups

    Args:
        group_id (str):
        user_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault | UserWithSeparatedGroupsSchema]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        user_id=user_id,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    index_immediately: bool | Unset = UNSET,
) -> (
    Any
    | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault
    | UserWithSeparatedGroupsSchema
    | None
):
    """Add user into a role group


    Required roles:
     - can_write_role_groups

    Args:
        group_id (str):
        user_id (str):
        index_immediately (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostRoleGroupsByGroupIdUsersByUserIdResponseDefault | UserWithSeparatedGroupsSchema
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            user_id=user_id,
            client=client,
            index_immediately=index_immediately,
        )
    ).parsed
