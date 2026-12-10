from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.put_scim_config_by_config_id_groups_response_default import (
    PutScimConfigByConfigIdGroupsResponseDefault,
)
from ...models.scim_mark_groups_request_schema import SCIMMarkGroupsRequestSchema
from ...models.scim_mark_groups_response_schema import SCIMMarkGroupsResponseSchema
from ...types import Response


def _get_kwargs(
    config_id: str,
    *,
    body: SCIMMarkGroupsRequestSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/scim/config/{config_id}/groups/".format(
            config_id=quote(str(config_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema:
    if response.status_code == 200:
        response_200 = SCIMMarkGroupsResponseSchema.from_dict(response.json())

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

    response_default = PutScimConfigByConfigIdGroupsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema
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
    body: SCIMMarkGroupsRequestSchema,
) -> Response[
    Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema
]:
    """Mark existing iconik groups as managed by a SCIM config

     <br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops being
    treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.<br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops
    being treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.
    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMMarkGroupsRequestSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema]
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
    body: SCIMMarkGroupsRequestSchema,
) -> (
    Any
    | PutScimConfigByConfigIdGroupsResponseDefault
    | SCIMMarkGroupsResponseSchema
    | None
):
    """Mark existing iconik groups as managed by a SCIM config

     <br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops being
    treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.<br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops
    being treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.
    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMMarkGroupsRequestSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema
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
    body: SCIMMarkGroupsRequestSchema,
) -> Response[
    Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema
]:
    """Mark existing iconik groups as managed by a SCIM config

     <br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops being
    treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.<br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops
    being treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.
    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMMarkGroupsRequestSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema]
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
    body: SCIMMarkGroupsRequestSchema,
) -> (
    Any
    | PutScimConfigByConfigIdGroupsResponseDefault
    | SCIMMarkGroupsResponseSchema
    | None
):
    """Mark existing iconik groups as managed by a SCIM config

     <br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops being
    treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.<br/>Once marked, the IdP controls the group's name and membership, and the<br/>group stops
    being treated as a SAML group. The Everyone group and groups<br/>managed by another SCIM config are
    refused.
    Required roles:
     - can_write_identity_providers

    Args:
        config_id (str):
        body (SCIMMarkGroupsRequestSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutScimConfigByConfigIdGroupsResponseDefault | SCIMMarkGroupsResponseSchema
    """

    return (
        await asyncio_detailed(
            config_id=config_id,
            client=client,
            body=body,
        )
    ).parsed
