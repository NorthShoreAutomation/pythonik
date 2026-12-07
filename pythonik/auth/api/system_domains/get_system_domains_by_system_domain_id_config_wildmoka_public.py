from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_system_domains_by_system_domain_id_config_wildmoka_public_response_default import (
    GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault,
)
from ...models.system_domain_wildmoka_config_public_schema import (
    SystemDomainWildmokaConfigPublicSchema,
)
from ...types import Response


def _get_kwargs(
    system_domain_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/system_domains/{system_domain_id}/config/wildmoka/public/".format(
            system_domain_id=quote(str(system_domain_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
):
    if response.status_code == 200:
        response_200 = SystemDomainWildmokaConfigPublicSchema.from_dict(response.json())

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

    response_default = (
        GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    system_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
]:
    """Returns the Wildmoka config of a system domain with the secret key redacted

    Args:
        system_domain_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault | SystemDomainWildmokaConfigPublicSchema]
    """

    kwargs = _get_kwargs(
        system_domain_id=system_domain_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    system_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
    | None
):
    """Returns the Wildmoka config of a system domain with the secret key redacted

    Args:
        system_domain_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault | SystemDomainWildmokaConfigPublicSchema
    """

    return sync_detailed(
        system_domain_id=system_domain_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    system_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
]:
    """Returns the Wildmoka config of a system domain with the secret key redacted

    Args:
        system_domain_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault | SystemDomainWildmokaConfigPublicSchema]
    """

    kwargs = _get_kwargs(
        system_domain_id=system_domain_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    system_domain_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault
    | SystemDomainWildmokaConfigPublicSchema
    | None
):
    """Returns the Wildmoka config of a system domain with the secret key redacted

    Args:
        system_domain_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetSystemDomainsBySystemDomainIdConfigWildmokaPublicResponseDefault | SystemDomainWildmokaConfigPublicSchema
    """

    return (
        await asyncio_detailed(
            system_domain_id=system_domain_id,
            client=client,
        )
    ).parsed
