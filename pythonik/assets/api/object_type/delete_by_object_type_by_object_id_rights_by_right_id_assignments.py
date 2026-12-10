from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_by_object_type_by_object_id_rights_by_right_id_assignments_response_default import (
    DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault,
)
from ...types import Response


def _get_kwargs(
    object_type: str,
    object_id: str,
    right_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/{object_type}/{object_id}/rights/{right_id}/assignments/".format(
            object_type=quote(str(object_type), safe=""),
            object_id=quote(str(object_id), safe=""),
            right_id=quote(str(right_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault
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
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault
]:
    """Detaches a right from this object only


    Required roles:
     - can_delete_rights_assignments

    Args:
        object_type (str):
        object_id (str):
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        right_id=right_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    object_type: str,
    object_id: str,
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault | None:
    """Detaches a right from this object only


    Required roles:
     - can_delete_rights_assignments

    Args:
        object_type (str):
        object_id (str):
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault
    """

    return sync_detailed(
        object_type=object_type,
        object_id=object_id,
        right_id=right_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    object_type: str,
    object_id: str,
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault
]:
    """Detaches a right from this object only


    Required roles:
     - can_delete_rights_assignments

    Args:
        object_type (str):
        object_id (str):
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault]
    """

    kwargs = _get_kwargs(
        object_type=object_type,
        object_id=object_id,
        right_id=right_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    object_type: str,
    object_id: str,
    right_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault | None:
    """Detaches a right from this object only


    Required roles:
     - can_delete_rights_assignments

    Args:
        object_type (str):
        object_id (str):
        right_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteByObjectTypeByObjectIdRightsByRightIdAssignmentsResponseDefault
    """

    return (
        await asyncio_detailed(
            object_type=object_type,
            object_id=object_id,
            right_id=right_id,
            client=client,
        )
    ).parsed
