from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delete_collections_by_collection_id_contents_by_object_type_by_object_id_response_default import (
    DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/collections/{collection_id}/contents/{object_type}/{object_id}/".format(
            collection_id=quote(str(collection_id), safe=""),
            object_type=quote(str(object_type), safe=""),
            object_id=quote(str(object_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault:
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

    response_default = DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[
    Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
]:
    """Delete a particular content object in a collection by id


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    low_priority_indexing: bool | Unset = UNSET,
) -> (
    Any
    | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    | None
):
    """Delete a particular content object in a collection by id


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        client=client,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[
    Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
]:
    """Delete a particular content object in a collection by id


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    low_priority_indexing: bool | Unset = UNSET,
) -> (
    Any
    | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    | None
):
    """Delete a particular content object in a collection by id


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            object_type=object_type,
            object_id=object_id,
            client=client,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
