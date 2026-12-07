from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_collections_by_collection_id_response_default import (
    DeleteCollectionsByCollectionIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    *,
    trigger_storage_event: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["trigger_storage_event"] = trigger_storage_event

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/collections/{collection_id}/".format(
            collection_id=quote(str(collection_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteCollectionsByCollectionIdResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    response_default = DeleteCollectionsByCollectionIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeleteCollectionsByCollectionIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    trigger_storage_event: bool | Unset = UNSET,
) -> Response[Any | DeleteCollectionsByCollectionIdResponseDefault]:
    """Delete a particular collection by id


    Required roles:
     - can_delete_collections

    Args:
        collection_id (str):
        trigger_storage_event (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteCollectionsByCollectionIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        trigger_storage_event=trigger_storage_event,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    trigger_storage_event: bool | Unset = UNSET,
) -> Any | DeleteCollectionsByCollectionIdResponseDefault | None:
    """Delete a particular collection by id


    Required roles:
     - can_delete_collections

    Args:
        collection_id (str):
        trigger_storage_event (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteCollectionsByCollectionIdResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        trigger_storage_event=trigger_storage_event,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    trigger_storage_event: bool | Unset = UNSET,
) -> Response[Any | DeleteCollectionsByCollectionIdResponseDefault]:
    """Delete a particular collection by id


    Required roles:
     - can_delete_collections

    Args:
        collection_id (str):
        trigger_storage_event (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteCollectionsByCollectionIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        trigger_storage_event=trigger_storage_event,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    trigger_storage_event: bool | Unset = UNSET,
) -> Any | DeleteCollectionsByCollectionIdResponseDefault | None:
    """Delete a particular collection by id


    Required roles:
     - can_delete_collections

    Args:
        collection_id (str):
        trigger_storage_event (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteCollectionsByCollectionIdResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            trigger_storage_event=trigger_storage_event,
        )
    ).parsed
