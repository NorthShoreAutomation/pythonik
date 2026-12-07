from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_ac_ls_schema import DeleteACLsSchema
from ...models.delete_acl_by_object_type_response_default import (
    DeleteAclByObjectTypeResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    object_type: str,
    *,
    body: DeleteACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/acl/{object_type}/".format(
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
) -> Any | DeleteAclByObjectTypeResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = DeleteAclByObjectTypeResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteAclByObjectTypeResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | DeleteAclByObjectTypeResponseDefault]:
    """Delete acls for multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteAclByObjectTypeResponseDefault]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | DeleteAclByObjectTypeResponseDefault | None:
    """Delete acls for multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteAclByObjectTypeResponseDefault
    """

    return sync_detailed(
        object_type=object_type,
        client=client,
        body=body,
        ignore_reindexing=ignore_reindexing,
    ).parsed


async def asyncio_detailed(
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | DeleteAclByObjectTypeResponseDefault]:
    """Delete acls for multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteAclByObjectTypeResponseDefault]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    object_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | DeleteAclByObjectTypeResponseDefault | None:
    """Delete acls for multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteAclByObjectTypeResponseDefault
    """

    return (
        await asyncio_detailed(
            object_type=object_type,
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
        )
    ).parsed
