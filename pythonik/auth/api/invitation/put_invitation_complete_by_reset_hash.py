from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.complete_invitation_schema import CompleteInvitationSchema
from ...models.invitation_response_schema import InvitationResponseSchema
from ...models.put_invitation_complete_by_reset_hash_response_default import (
    PutInvitationCompleteByResetHashResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    reset_hash: str,
    *,
    body: CompleteInvitationSchema,
    app_name: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["app_name"] = app_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/invitation/complete/{reset_hash}/".format(
            reset_hash=quote(str(reset_hash), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault:
    if response.status_code == 200:
        response_200 = InvitationResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 419:
        response_419 = cast(Any, None)
        return response_419

    response_default = PutInvitationCompleteByResetHashResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reset_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteInvitationSchema,
    app_name: str | Unset = UNSET,
) -> Response[
    Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault
]:
    """Completes invitation by setting password and other user details

    Args:
        reset_hash (str):
        app_name (str | Unset):
        body (CompleteInvitationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault]
    """

    kwargs = _get_kwargs(
        reset_hash=reset_hash,
        body=body,
        app_name=app_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    reset_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteInvitationSchema,
    app_name: str | Unset = UNSET,
) -> (
    Any
    | InvitationResponseSchema
    | PutInvitationCompleteByResetHashResponseDefault
    | None
):
    """Completes invitation by setting password and other user details

    Args:
        reset_hash (str):
        app_name (str | Unset):
        body (CompleteInvitationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault
    """

    return sync_detailed(
        reset_hash=reset_hash,
        client=client,
        body=body,
        app_name=app_name,
    ).parsed


async def asyncio_detailed(
    reset_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteInvitationSchema,
    app_name: str | Unset = UNSET,
) -> Response[
    Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault
]:
    """Completes invitation by setting password and other user details

    Args:
        reset_hash (str):
        app_name (str | Unset):
        body (CompleteInvitationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault]
    """

    kwargs = _get_kwargs(
        reset_hash=reset_hash,
        body=body,
        app_name=app_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    reset_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteInvitationSchema,
    app_name: str | Unset = UNSET,
) -> (
    Any
    | InvitationResponseSchema
    | PutInvitationCompleteByResetHashResponseDefault
    | None
):
    """Completes invitation by setting password and other user details

    Args:
        reset_hash (str):
        app_name (str | Unset):
        body (CompleteInvitationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvitationResponseSchema | PutInvitationCompleteByResetHashResponseDefault
    """

    return (
        await asyncio_detailed(
            reset_hash=reset_hash,
            client=client,
            body=body,
            app_name=app_name,
        )
    ).parsed
