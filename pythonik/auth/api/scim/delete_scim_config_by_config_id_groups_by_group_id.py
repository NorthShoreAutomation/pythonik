from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_scim_config_by_config_id_groups_by_group_id_response_default import (
    DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    config_id: str,
    group_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/scim/config/{config_id}/groups/{group_id}/".format(
            config_id=quote(str(config_id), safe=""),
            group_id=quote(str(group_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = (
        DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    config_id: str,
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault]:
    """Stop a SCIM config from managing a group (the group is kept)


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        group_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
        group_id=group_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    config_id: str,
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault | None:
    """Stop a SCIM config from managing a group (the group is kept)


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        group_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault
    """

    return sync_detailed(
        config_id=config_id,
        group_id=group_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    config_id: str,
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault]:
    """Stop a SCIM config from managing a group (the group is kept)


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        group_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
        group_id=group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    config_id: str,
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault | None:
    """Stop a SCIM config from managing a group (the group is kept)


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        group_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteScimConfigByConfigIdGroupsByGroupIdResponseDefault
    """

    return (
        await asyncio_detailed(
            config_id=config_id,
            group_id=group_id,
            client=client,
        )
    ).parsed
