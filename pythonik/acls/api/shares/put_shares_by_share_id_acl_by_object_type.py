from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_ac_ls_result_schema import CreateACLsResultSchema
from ...models.create_share_ac_ls_schema import CreateShareACLsSchema
from ...models.put_shares_by_share_id_acl_by_object_type_response_default import (
    PutSharesByShareIdAclByObjectTypeResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    share_id: str,
    object_type: str,
    *,
    body: CreateShareACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/shares/{share_id}/acl/{object_type}/".format(
            share_id=quote(str(share_id), safe=""),
            object_type=quote(str(object_type), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault:
    if response.status_code == 200:
        response_200 = CreateACLsResultSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PutSharesByShareIdAclByObjectTypeResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    share_id: str,
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[
    Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault
]:
    """Create a new acl for multiple share objects


    Required roles:
     - can_write_acls

    Args:
        share_id (str):
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (CreateShareACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault]
    """

    kwargs = _get_kwargs(
        share_id=share_id,
        object_type=object_type,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    share_id: str,
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> (
    Any
    | CreateACLsResultSchema
    | PutSharesByShareIdAclByObjectTypeResponseDefault
    | None
):
    """Create a new acl for multiple share objects


    Required roles:
     - can_write_acls

    Args:
        share_id (str):
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (CreateShareACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault
    """

    return sync_detailed(
        share_id=share_id,
        object_type=object_type,
        client=client,
        body=body,
        ignore_reindexing=ignore_reindexing,
    ).parsed


async def asyncio_detailed(
    share_id: str,
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[
    Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault
]:
    """Create a new acl for multiple share objects


    Required roles:
     - can_write_acls

    Args:
        share_id (str):
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (CreateShareACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault]
    """

    kwargs = _get_kwargs(
        share_id=share_id,
        object_type=object_type,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    share_id: str,
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> (
    Any
    | CreateACLsResultSchema
    | PutSharesByShareIdAclByObjectTypeResponseDefault
    | None
):
    """Create a new acl for multiple share objects


    Required roles:
     - can_write_acls

    Args:
        share_id (str):
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (CreateShareACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateACLsResultSchema | PutSharesByShareIdAclByObjectTypeResponseDefault
    """

    return (
        await asyncio_detailed(
            share_id=share_id,
            object_type=object_type,
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
        )
    ).parsed
