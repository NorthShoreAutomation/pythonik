from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_acl_by_object_type_content_response_default import (
    DeleteAclByObjectTypeContentResponseDefault,
)
from ...models.delete_bulk_ac_ls_schema import DeleteBulkACLsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    object_type: str,
    *,
    body: DeleteBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/acl/{object_type}/content/".format(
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
) -> Any | DeleteAclByObjectTypeContentResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 501:
        response_501 = cast(Any, None)
        return response_501

    response_default = DeleteAclByObjectTypeContentResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteAclByObjectTypeContentResponseDefault]:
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
    body: DeleteBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | DeleteAclByObjectTypeContentResponseDefault]:
    """Delete acls for content of multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteAclByObjectTypeContentResponseDefault]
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
    body: DeleteBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | DeleteAclByObjectTypeContentResponseDefault | None:
    """Delete acls for content of multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteAclByObjectTypeContentResponseDefault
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
    body: DeleteBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | DeleteAclByObjectTypeContentResponseDefault]:
    """Delete acls for content of multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteAclByObjectTypeContentResponseDefault]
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
    body: DeleteBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | DeleteAclByObjectTypeContentResponseDefault | None:
    """Delete acls for content of multiple objects


    Required roles:
     - can_delete_acls

    Args:
        object_type (str):
        ignore_reindexing (bool | Unset):
        body (DeleteBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteAclByObjectTypeContentResponseDefault
    """

    return (
        await asyncio_detailed(
            object_type=object_type,
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
        )
    ).parsed
