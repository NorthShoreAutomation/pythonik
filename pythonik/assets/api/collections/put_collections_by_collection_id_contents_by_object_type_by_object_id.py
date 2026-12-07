from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.collection_content_ordering_schema import CollectionContentOrderingSchema
from ...models.put_collections_by_collection_id_contents_by_object_type_by_object_id_response_default import (
    PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    body: CollectionContentOrderingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/collections/{collection_id}/contents/{object_type}/{object_id}/".format(
            collection_id=quote(str(collection_id), safe=""),
            object_type=quote(str(object_type), safe=""),
            object_id=quote(str(object_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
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
    body: CollectionContentOrderingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[
    Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
]:
    """Update an order of a particular content object in a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):
        body (CollectionContentOrderingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        body=body,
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
    body: CollectionContentOrderingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> (
    Any
    | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    | None
):
    """Update an order of a particular content object in a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):
        body (CollectionContentOrderingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    object_type: str,
    object_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionContentOrderingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[
    Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
]:
    """Update an order of a particular content object in a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):
        body (CollectionContentOrderingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        object_type=object_type,
        object_id=object_id,
        body=body,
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
    body: CollectionContentOrderingSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> (
    Any
    | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    | None
):
    """Update an order of a particular content object in a collection


    Required roles:
     - can_write_collections

    Args:
        collection_id (str):
        object_type (str):
        object_id (str):
        low_priority_indexing (bool | Unset):
        body (CollectionContentOrderingSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutCollectionsByCollectionIdContentsByObjectTypeByObjectIdResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            object_type=object_type,
            object_id=object_id,
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
