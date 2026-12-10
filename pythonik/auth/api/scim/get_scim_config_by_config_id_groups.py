from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_scim_config_by_config_id_groups_response_default import (
    GetScimConfigByConfigIdGroupsResponseDefault,
)
from ...models.scim_managed_group_list_schema import SCIMManagedGroupListSchema
from ...types import Response


def _get_kwargs(
    config_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scim/config/{config_id}/groups/".format(
            config_id=quote(str(config_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema:
    if response.status_code == 200:
        response_200 = SCIMManagedGroupListSchema.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = GetScimConfigByConfigIdGroupsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema
]:
    """List the iconik groups managed by a SCIM config


    Required roles:
     - can_read_identity_providers

    Args:
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimConfigByConfigIdGroupsResponseDefault
    | SCIMManagedGroupListSchema
    | None
):
    """List the iconik groups managed by a SCIM config


    Required roles:
     - can_read_identity_providers

    Args:
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema
    """

    return sync_detailed(
        config_id=config_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema
]:
    """List the iconik groups managed by a SCIM config


    Required roles:
     - can_read_identity_providers

    Args:
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimConfigByConfigIdGroupsResponseDefault
    | SCIMManagedGroupListSchema
    | None
):
    """List the iconik groups managed by a SCIM config


    Required roles:
     - can_read_identity_providers

    Args:
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimConfigByConfigIdGroupsResponseDefault | SCIMManagedGroupListSchema
    """

    return (
        await asyncio_detailed(
            config_id=config_id,
            client=client,
        )
    ).parsed
