from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_rights_usage_terms_by_usage_term_id_response_default import (
    DeleteRightsUsageTermsByUsageTermIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    usage_term_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/rights/usage_terms/{usage_term_id}/".format(
            usage_term_id=quote(str(usage_term_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = DeleteRightsUsageTermsByUsageTermIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    usage_term_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault]:
    """Deletes a usage term option. Rights that use it keep showing its name.


    Required roles:
     - can_delete_rights

    Args:
        usage_term_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault]
    """

    kwargs = _get_kwargs(
        usage_term_id=usage_term_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    usage_term_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault | None:
    """Deletes a usage term option. Rights that use it keep showing its name.


    Required roles:
     - can_delete_rights

    Args:
        usage_term_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault
    """

    return sync_detailed(
        usage_term_id=usage_term_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    usage_term_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault]:
    """Deletes a usage term option. Rights that use it keep showing its name.


    Required roles:
     - can_delete_rights

    Args:
        usage_term_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault]
    """

    kwargs = _get_kwargs(
        usage_term_id=usage_term_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    usage_term_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault | None:
    """Deletes a usage term option. Rights that use it keep showing its name.


    Required roles:
     - can_delete_rights

    Args:
        usage_term_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRightsUsageTermsByUsageTermIdResponseDefault
    """

    return (
        await asyncio_detailed(
            usage_term_id=usage_term_id,
            client=client,
        )
    ).parsed
