from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_storages_dropbox_webhook_response_default import (
    GetStoragesDropboxWebhookResponseDefault,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    challenge: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["challenge"] = challenge

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/storages/dropbox/webhook/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetStoragesDropboxWebhookResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    response_default = GetStoragesDropboxWebhookResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetStoragesDropboxWebhookResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    challenge: str,
) -> Response[Any | GetStoragesDropboxWebhookResponseDefault]:
    """Echo the Dropbox webhook verification challenge

    Args:
        challenge (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetStoragesDropboxWebhookResponseDefault]
    """

    kwargs = _get_kwargs(
        challenge=challenge,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    challenge: str,
) -> Any | GetStoragesDropboxWebhookResponseDefault | None:
    """Echo the Dropbox webhook verification challenge

    Args:
        challenge (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetStoragesDropboxWebhookResponseDefault
    """

    return sync_detailed(
        client=client,
        challenge=challenge,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    challenge: str,
) -> Response[Any | GetStoragesDropboxWebhookResponseDefault]:
    """Echo the Dropbox webhook verification challenge

    Args:
        challenge (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetStoragesDropboxWebhookResponseDefault]
    """

    kwargs = _get_kwargs(
        challenge=challenge,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    challenge: str,
) -> Any | GetStoragesDropboxWebhookResponseDefault | None:
    """Echo the Dropbox webhook verification challenge

    Args:
        challenge (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetStoragesDropboxWebhookResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            challenge=challenge,
        )
    ).parsed
