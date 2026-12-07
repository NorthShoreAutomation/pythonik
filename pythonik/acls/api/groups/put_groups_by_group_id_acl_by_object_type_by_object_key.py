from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.group_acl_schema import GroupACLSchema
from ...models.put_groups_by_group_id_acl_by_object_type_by_object_key_response_default import (
    PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    group_id: str,
    object_type: str,
    object_key: str,
    *,
    body: GroupACLSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/groups/{group_id}/acl/{object_type}/{object_key}/".format(
            group_id=quote(str(group_id), safe=""),
            object_type=quote(str(object_type), safe=""),
            object_key=quote(str(object_key), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault:
    if response.status_code == 200:
        response_200 = GroupACLSchema.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = GroupACLSchema.from_dict(response.json())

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

    response_default = (
        PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    object_type: str,
    object_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: GroupACLSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[
    Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
]:
    """Update or create group acl for an object


    Required roles:
     - can_write_acls

    Args:
        group_id (str):
        object_type (str):
        object_key (str):
        ignore_reindexing (bool | Unset):
        body (GroupACLSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        object_type=object_type,
        object_key=object_key,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    object_type: str,
    object_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: GroupACLSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> (
    Any
    | GroupACLSchema
    | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
    | None
):
    """Update or create group acl for an object


    Required roles:
     - can_write_acls

    Args:
        group_id (str):
        object_type (str):
        object_key (str):
        ignore_reindexing (bool | Unset):
        body (GroupACLSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
    """

    return sync_detailed(
        group_id=group_id,
        object_type=object_type,
        object_key=object_key,
        client=client,
        body=body,
        ignore_reindexing=ignore_reindexing,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    object_type: str,
    object_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: GroupACLSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[
    Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
]:
    """Update or create group acl for an object


    Required roles:
     - can_write_acls

    Args:
        group_id (str):
        object_type (str):
        object_key (str):
        ignore_reindexing (bool | Unset):
        body (GroupACLSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        object_type=object_type,
        object_key=object_key,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    object_type: str,
    object_key: str,
    *,
    client: AuthenticatedClient | Client,
    body: GroupACLSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> (
    Any
    | GroupACLSchema
    | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
    | None
):
    """Update or create group acl for an object


    Required roles:
     - can_write_acls

    Args:
        group_id (str):
        object_type (str):
        object_key (str):
        ignore_reindexing (bool | Unset):
        body (GroupACLSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GroupACLSchema | PutGroupsByGroupIdAclByObjectTypeByObjectKeyResponseDefault
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            object_type=object_type,
            object_key=object_key,
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
        )
    ).parsed
