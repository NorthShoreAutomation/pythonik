from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.patch_scim_config_by_config_id_response_default import (
    PatchScimConfigByConfigIdResponseDefault,
)
from ...models.scim_config_schema import SCIMConfigSchema
from ...types import Response


def _get_kwargs(
    config_id: str,
    *,
    body: SCIMConfigSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/scim/config/{config_id}/".format(
            config_id=quote(str(config_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema:
    if response.status_code == 200:
        response_200 = SCIMConfigSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PatchScimConfigByConfigIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema]:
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
    body: SCIMConfigSchema,
) -> Response[Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema]:
    """Update a SCIM provisioning config


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMConfigSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SCIMConfigSchema,
) -> Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema | None:
    """Update a SCIM provisioning config


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMConfigSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema
    """

    return sync_detailed(
        config_id=config_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SCIMConfigSchema,
) -> Response[Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema]:
    """Update a SCIM provisioning config


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMConfigSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema]
    """

    kwargs = _get_kwargs(
        config_id=config_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    config_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SCIMConfigSchema,
) -> Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema | None:
    """Update a SCIM provisioning config


    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMConfigSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PatchScimConfigByConfigIdResponseDefault | SCIMConfigSchema
    """

    return (
        await asyncio_detailed(
            config_id=config_id,
            client=client,
            body=body,
        )
    ).parsed
