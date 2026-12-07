from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_logos_response_default import GetLogosResponseDefault
from ...models.logos_schema import LogosSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    per_page: int | Unset = UNSET,
    generate_signed_url: bool | Unset = UNSET,
    last_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["per_page"] = per_page

    params["generate_signed_url"] = generate_signed_url

    params["last_id"] = last_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/logos/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetLogosResponseDefault | LogosSchema:
    if response.status_code == 200:
        response_200 = LogosSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = GetLogosResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetLogosResponseDefault | LogosSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    generate_signed_url: bool | Unset = UNSET,
    last_id: str | Unset = UNSET,
) -> Response[Any | GetLogosResponseDefault | LogosSchema]:
    """Get all saved logos for the domain


    Required roles:
     - can_read_portals

    Args:
        per_page (int | Unset):
        generate_signed_url (bool | Unset):
        last_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetLogosResponseDefault | LogosSchema]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        generate_signed_url=generate_signed_url,
        last_id=last_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    generate_signed_url: bool | Unset = UNSET,
    last_id: str | Unset = UNSET,
) -> Any | GetLogosResponseDefault | LogosSchema | None:
    """Get all saved logos for the domain


    Required roles:
     - can_read_portals

    Args:
        per_page (int | Unset):
        generate_signed_url (bool | Unset):
        last_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetLogosResponseDefault | LogosSchema
    """

    return sync_detailed(
        client=client,
        per_page=per_page,
        generate_signed_url=generate_signed_url,
        last_id=last_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    generate_signed_url: bool | Unset = UNSET,
    last_id: str | Unset = UNSET,
) -> Response[Any | GetLogosResponseDefault | LogosSchema]:
    """Get all saved logos for the domain


    Required roles:
     - can_read_portals

    Args:
        per_page (int | Unset):
        generate_signed_url (bool | Unset):
        last_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetLogosResponseDefault | LogosSchema]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        generate_signed_url=generate_signed_url,
        last_id=last_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    generate_signed_url: bool | Unset = UNSET,
    last_id: str | Unset = UNSET,
) -> Any | GetLogosResponseDefault | LogosSchema | None:
    """Get all saved logos for the domain


    Required roles:
     - can_read_portals

    Args:
        per_page (int | Unset):
        generate_signed_url (bool | Unset):
        last_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetLogosResponseDefault | LogosSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            per_page=per_page,
            generate_signed_url=generate_signed_url,
            last_id=last_id,
        )
    ).parsed
