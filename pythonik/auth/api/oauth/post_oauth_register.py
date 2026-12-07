from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.o_auth_client_registration_response_schema import (
    OAuthClientRegistrationResponseSchema,
)
from ...models.o_auth_client_registration_schema import OAuthClientRegistrationSchema
from ...models.post_oauth_register_response_default import (
    PostOauthRegisterResponseDefault,
)
from ...types import Response


def _get_kwargs(
    *,
    body: OAuthClientRegistrationSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/oauth/register/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault:
    if response.status_code == 201:
        response_201 = OAuthClientRegistrationResponseSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PostOauthRegisterResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthClientRegistrationSchema,
) -> Response[
    Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault
]:
    """Register an OAuth2 client (Dynamic Client Registration, RFC 7591)

     <br/>For marketplace MCP clients that don't use a Client ID Metadata Document.<br/>Public clients
    only (no client_secret), with allowlisted redirect URIs.<br/>The same redirect URIs always get the
    same client_id. A domain gets an app<br/>for the client when one of its admins approves it at
    /oauth/authorize/.

    Args:
        body (OAuthClientRegistrationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthClientRegistrationSchema,
) -> (
    Any
    | OAuthClientRegistrationResponseSchema
    | PostOauthRegisterResponseDefault
    | None
):
    """Register an OAuth2 client (Dynamic Client Registration, RFC 7591)

     <br/>For marketplace MCP clients that don't use a Client ID Metadata Document.<br/>Public clients
    only (no client_secret), with allowlisted redirect URIs.<br/>The same redirect URIs always get the
    same client_id. A domain gets an app<br/>for the client when one of its admins approves it at
    /oauth/authorize/.

    Args:
        body (OAuthClientRegistrationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthClientRegistrationSchema,
) -> Response[
    Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault
]:
    """Register an OAuth2 client (Dynamic Client Registration, RFC 7591)

     <br/>For marketplace MCP clients that don't use a Client ID Metadata Document.<br/>Public clients
    only (no client_secret), with allowlisted redirect URIs.<br/>The same redirect URIs always get the
    same client_id. A domain gets an app<br/>for the client when one of its admins approves it at
    /oauth/authorize/.

    Args:
        body (OAuthClientRegistrationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthClientRegistrationSchema,
) -> (
    Any
    | OAuthClientRegistrationResponseSchema
    | PostOauthRegisterResponseDefault
    | None
):
    """Register an OAuth2 client (Dynamic Client Registration, RFC 7591)

     <br/>For marketplace MCP clients that don't use a Client ID Metadata Document.<br/>Public clients
    only (no client_secret), with allowlisted redirect URIs.<br/>The same redirect URIs always get the
    same client_id. A domain gets an app<br/>for the client when one of its admins approves it at
    /oauth/authorize/.

    Args:
        body (OAuthClientRegistrationSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OAuthClientRegistrationResponseSchema | PostOauthRegisterResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
