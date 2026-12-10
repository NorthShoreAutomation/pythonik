from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_by_object_type_by_object_id_shares_response_default import (
    PostByObjectTypeByObjectIdSharesResponseDefault,
)
from ...models.share_create_schema import ShareCreateSchema
from ...models.share_schema import ShareSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    object_type: str,
    object_id: str,
    *,
    body: ShareCreateSchema,
    is_approval: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["is_approval"] = is_approval

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{object_type}/{object_id}/shares/".format(
            object_type=quote(str(object_type), safe=""),
            object_id=quote(str(object_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema:
    if response.status_code == 202:
        response_202 = ShareSchema.from_dict(response.json())

        return response_202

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

    response_default = PostByObjectTypeByObjectIdSharesResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCreateSchema,
    is_approval: bool | Unset = UNSET,
) -> Response[Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema]:
    """Create a new share.


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        is_approval (bool | Unset):
        body (ShareCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        body=body,
        is_approval=is_approval,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCreateSchema,
    is_approval: bool | Unset = UNSET,
) -> Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema | None:
    """Create a new share.


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        is_approval (bool | Unset):
        body (ShareCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema
    """

    return sync_detailed(
        object_type=object_type,
        object_id=object_id,
        client=client,
        body=body,
        is_approval=is_approval,
    ).parsed


async def asyncio_detailed(
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCreateSchema,
    is_approval: bool | Unset = UNSET,
) -> Response[Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema]:
    """Create a new share.


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        is_approval (bool | Unset):
        body (ShareCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        body=body,
        is_approval=is_approval,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCreateSchema,
    is_approval: bool | Unset = UNSET,
) -> Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema | None:
    """Create a new share.


    Required roles:
     - can_write_shares

    Args:
        object_type (str):
        object_id (str):
        is_approval (bool | Unset):
        body (ShareCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostByObjectTypeByObjectIdSharesResponseDefault | ShareSchema
    """

    return (
        await asyncio_detailed(
            object_type=object_type,
            object_id=object_id,
            client=client,
            body=body,
            is_approval=is_approval,
        )
    ).parsed
