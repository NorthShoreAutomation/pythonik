from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_scim_config_response_default import GetScimConfigResponseDefault
from ...models.scim_config_list_schema import SCIMConfigListSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    identity_provider_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["identity_provider_id"] = identity_provider_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scim/config/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetScimConfigResponseDefault | SCIMConfigListSchema:
    if response.status_code == 200:
        response_200 = SCIMConfigListSchema.from_dict(response.json())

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

    response_default = GetScimConfigResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetScimConfigResponseDefault | SCIMConfigListSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    identity_provider_id: str | Unset = UNSET,
) -> Response[Any | GetScimConfigResponseDefault | SCIMConfigListSchema]:
    """List SCIM provisioning configs


    Required roles:
     - can_read_identity_providers

    Args:
        identity_provider_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimConfigResponseDefault | SCIMConfigListSchema]
    """

    kwargs = _get_kwargs(
        identity_provider_id=identity_provider_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    identity_provider_id: str | Unset = UNSET,
) -> Any | GetScimConfigResponseDefault | SCIMConfigListSchema | None:
    """List SCIM provisioning configs


    Required roles:
     - can_read_identity_providers

    Args:
        identity_provider_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimConfigResponseDefault | SCIMConfigListSchema
    """

    return sync_detailed(
        client=client,
        identity_provider_id=identity_provider_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    identity_provider_id: str | Unset = UNSET,
) -> Response[Any | GetScimConfigResponseDefault | SCIMConfigListSchema]:
    """List SCIM provisioning configs


    Required roles:
     - can_read_identity_providers

    Args:
        identity_provider_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimConfigResponseDefault | SCIMConfigListSchema]
    """

    kwargs = _get_kwargs(
        identity_provider_id=identity_provider_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    identity_provider_id: str | Unset = UNSET,
) -> Any | GetScimConfigResponseDefault | SCIMConfigListSchema | None:
    """List SCIM provisioning configs


    Required roles:
     - can_read_identity_providers

    Args:
        identity_provider_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimConfigResponseDefault | SCIMConfigListSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            identity_provider_id=identity_provider_id,
        )
    ).parsed
