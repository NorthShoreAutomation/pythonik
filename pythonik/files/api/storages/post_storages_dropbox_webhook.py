from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_storages_dropbox_webhook_response_default import (
    PostStoragesDropboxWebhookResponseDefault,
)
from ...types import Response


def _get_kwargs(
    *,
    x_dropbox_signature: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Dropbox-Signature"] = x_dropbox_signature

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/storages/dropbox/webhook/",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostStoragesDropboxWebhookResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    response_default = PostStoragesDropboxWebhookResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostStoragesDropboxWebhookResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_dropbox_signature: str,
) -> Response[Any | PostStoragesDropboxWebhookResponseDefault]:
    """Receive a Dropbox change notification

    Args:
        x_dropbox_signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostStoragesDropboxWebhookResponseDefault]
    """

    kwargs = _get_kwargs(
        x_dropbox_signature=x_dropbox_signature,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_dropbox_signature: str,
) -> Any | PostStoragesDropboxWebhookResponseDefault | None:
    """Receive a Dropbox change notification

    Args:
        x_dropbox_signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostStoragesDropboxWebhookResponseDefault
    """

    return sync_detailed(
        client=client,
        x_dropbox_signature=x_dropbox_signature,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_dropbox_signature: str,
) -> Response[Any | PostStoragesDropboxWebhookResponseDefault]:
    """Receive a Dropbox change notification

    Args:
        x_dropbox_signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostStoragesDropboxWebhookResponseDefault]
    """

    kwargs = _get_kwargs(
        x_dropbox_signature=x_dropbox_signature,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_dropbox_signature: str,
) -> Any | PostStoragesDropboxWebhookResponseDefault | None:
    """Receive a Dropbox change notification

    Args:
        x_dropbox_signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostStoragesDropboxWebhookResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            x_dropbox_signature=x_dropbox_signature,
        )
    ).parsed
