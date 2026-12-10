from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_rights_by_right_id_response_default import (
    DeleteRightsByRightIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    right_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/rights/{right_id}/".format(
            right_id=quote(str(right_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteRightsByRightIdResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = DeleteRightsByRightIdResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteRightsByRightIdResponseDefault]:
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
) -> Response[Any | DeleteRightsByRightIdResponseDefault]:
    """Deletes a right

     <br/>It needs the edit role for the right's status now. The right is gone at once. A right
    with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.<br/>It needs the edit role for the right's status now. The right is gone at once. A
    right with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.
    Required roles:
     - can_delete_rights

    Args:
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRightsByRightIdResponseDefault]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteRightsByRightIdResponseDefault | None:
    """Deletes a right

     <br/>It needs the edit role for the right's status now. The right is gone at once. A right
    with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.<br/>It needs the edit role for the right's status now. The right is gone at once. A
    right with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.
    Required roles:
     - can_delete_rights

    Args:
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRightsByRightIdResponseDefault
    """

    return sync_detailed(
        right_id=right_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteRightsByRightIdResponseDefault]:
    """Deletes a right

     <br/>It needs the edit role for the right's status now. The right is gone at once. A right
    with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.<br/>It needs the edit role for the right's status now. The right is gone at once. A
    right with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.
    Required roles:
     - can_delete_rights

    Args:
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRightsByRightIdResponseDefault]
    """

    kwargs = _get_kwargs(
        right_id=right_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteRightsByRightIdResponseDefault | None:
    """Deletes a right

     <br/>It needs the edit role for the right's status now. The right is gone at once. A right
    with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.<br/>It needs the edit role for the right's status now. The right is gone at once. A
    right with<br/>objects returns 202: it's removed from them, and they're reindexed, in the
    background.
    Required roles:
     - can_delete_rights

    Args:
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRightsByRightIdResponseDefault
    """

    return (
        await asyncio_detailed(
            right_id=right_id,
            client=client,
        )
    ).parsed
