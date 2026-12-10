from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.patch_rights_by_right_id_response_default import (
    PatchRightsByRightIdResponseDefault,
)
from ...models.right_schema import RightSchema
from ...types import Response


def _get_kwargs(
    right_id: str,
    *,
    body: RightSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/rights/{right_id}/".format(
            right_id=quote(str(right_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PatchRightsByRightIdResponseDefault | RightSchema:
    if response.status_code == 200:
        response_200 = RightSchema.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = RightSchema.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PatchRightsByRightIdResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PatchRightsByRightIdResponseDefault | RightSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RightSchema,
) -> Response[Any | PatchRightsByRightIdResponseDefault | RightSchema]:
    """Changes a right's terms, for every object it's assigned to

     <br/>It needs `can_write_rights` and the edit role for the rights status before and after, but
    no<br/>access to the right's objects, like editing a collection. On several objects, or on none
    yet,<br/>a change to its status, dates or usage term returns 202: the right changes at once, and
    its<br/>objects' search documents follow in the background.<br/>It needs `can_write_rights` and the
    edit role for the rights status before and after, but no<br/>access to the right's objects, like
    editing a collection. On several objects, or on none yet,<br/>a change to its status, dates or usage
    term returns 202: the right changes at once, and its<br/>objects' search documents follow in the
    background.
    Required roles:
     - can_write_rights

    Args:
        right_id (str):
        body (RightSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchRightsByRightIdResponseDefault | RightSchema]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RightSchema,
) -> Any | PatchRightsByRightIdResponseDefault | RightSchema | None:
    """Changes a right's terms, for every object it's assigned to

     <br/>It needs `can_write_rights` and the edit role for the rights status before and after, but
    no<br/>access to the right's objects, like editing a collection. On several objects, or on none
    yet,<br/>a change to its status, dates or usage term returns 202: the right changes at once, and
    its<br/>objects' search documents follow in the background.<br/>It needs `can_write_rights` and the
    edit role for the rights status before and after, but no<br/>access to the right's objects, like
    editing a collection. On several objects, or on none yet,<br/>a change to its status, dates or usage
    term returns 202: the right changes at once, and its<br/>objects' search documents follow in the
    background.
    Required roles:
     - can_write_rights

    Args:
        right_id (str):
        body (RightSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchRightsByRightIdResponseDefault | RightSchema
    """

    return sync_detailed(
        right_id=right_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RightSchema,
) -> Response[Any | PatchRightsByRightIdResponseDefault | RightSchema]:
    """Changes a right's terms, for every object it's assigned to

     <br/>It needs `can_write_rights` and the edit role for the rights status before and after, but
    no<br/>access to the right's objects, like editing a collection. On several objects, or on none
    yet,<br/>a change to its status, dates or usage term returns 202: the right changes at once, and
    its<br/>objects' search documents follow in the background.<br/>It needs `can_write_rights` and the
    edit role for the rights status before and after, but no<br/>access to the right's objects, like
    editing a collection. On several objects, or on none yet,<br/>a change to its status, dates or usage
    term returns 202: the right changes at once, and its<br/>objects' search documents follow in the
    background.
    Required roles:
     - can_write_rights

    Args:
        right_id (str):
        body (RightSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchRightsByRightIdResponseDefault | RightSchema]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RightSchema,
) -> Any | PatchRightsByRightIdResponseDefault | RightSchema | None:
    """Changes a right's terms, for every object it's assigned to

     <br/>It needs `can_write_rights` and the edit role for the rights status before and after, but
    no<br/>access to the right's objects, like editing a collection. On several objects, or on none
    yet,<br/>a change to its status, dates or usage term returns 202: the right changes at once, and
    its<br/>objects' search documents follow in the background.<br/>It needs `can_write_rights` and the
    edit role for the rights status before and after, but no<br/>access to the right's objects, like
    editing a collection. On several objects, or on none yet,<br/>a change to its status, dates or usage
    term returns 202: the right changes at once, and its<br/>objects' search documents follow in the
    background.
    Required roles:
     - can_write_rights

    Args:
        right_id (str):
        body (RightSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchRightsByRightIdResponseDefault | RightSchema
    """

    return (
        await asyncio_detailed(
            right_id=right_id,
            client=client,
            body=body,
        )
    ).parsed
