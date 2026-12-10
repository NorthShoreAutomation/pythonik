from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_scim_schemas_by_schema_id_response_200 import (
    GetScimSchemasBySchemaIdResponse200,
)
from ...models.get_scim_schemas_by_schema_id_response_default import (
    GetScimSchemasBySchemaIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    schema_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scim/v2/Schemas/{schema_id}/".format(
            schema_id=quote(str(schema_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
):
    if response.status_code == 200:
        response_200 = GetScimSchemasBySchemaIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = GetScimSchemasBySchemaIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    schema_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
]:
    """Get one SCIM schema by its URN (the `meta.location` of a /Schemas entry)

    Args:
        schema_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault]
    """

    kwargs = _get_kwargs(
        schema_id=schema_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    schema_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimSchemasBySchemaIdResponse200
    | GetScimSchemasBySchemaIdResponseDefault
    | None
):
    """Get one SCIM schema by its URN (the `meta.location` of a /Schemas entry)

    Args:
        schema_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
    """

    return sync_detailed(
        schema_id=schema_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    schema_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
]:
    """Get one SCIM schema by its URN (the `meta.location` of a /Schemas entry)

    Args:
        schema_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault]
    """

    kwargs = _get_kwargs(
        schema_id=schema_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    schema_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | GetScimSchemasBySchemaIdResponse200
    | GetScimSchemasBySchemaIdResponseDefault
    | None
):
    """Get one SCIM schema by its URN (the `meta.location` of a /Schemas entry)

    Args:
        schema_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetScimSchemasBySchemaIdResponse200 | GetScimSchemasBySchemaIdResponseDefault
    """

    return (
        await asyncio_detailed(
            schema_id=schema_id,
            client=client,
        )
    ).parsed
