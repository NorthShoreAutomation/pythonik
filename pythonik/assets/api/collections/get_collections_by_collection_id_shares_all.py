from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_collections_by_collection_id_shares_all_response_default import (
    GetCollectionsByCollectionIdSharesAllResponseDefault,
)
from ...models.shares_elastic_schema import SharesElasticSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    *,
    include_automatic_approval_share: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_automatic_approval_share"] = include_automatic_approval_share

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/collections/{collection_id}/shares/all/".format(
            collection_id=quote(str(collection_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema:
    if response.status_code == 200:
        response_200 = SharesElasticSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = GetCollectionsByCollectionIdSharesAllResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema
]:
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
    include_automatic_approval_share: bool | Unset = UNSET,
) -> Response[
    Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema
]:
    """Get list of collection's shares including all direct and indirect shares that were made by

     sharing collections that contain the collectionsharing collections that contain the collection
    Required roles:
     - can_read_shares

    Args:
        collection_id (str):
        include_automatic_approval_share (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        include_automatic_approval_share=include_automatic_approval_share,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_automatic_approval_share: bool | Unset = UNSET,
) -> (
    Any
    | GetCollectionsByCollectionIdSharesAllResponseDefault
    | SharesElasticSchema
    | None
):
    """Get list of collection's shares including all direct and indirect shares that were made by

     sharing collections that contain the collectionsharing collections that contain the collection
    Required roles:
     - can_read_shares

    Args:
        collection_id (str):
        include_automatic_approval_share (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        include_automatic_approval_share=include_automatic_approval_share,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_automatic_approval_share: bool | Unset = UNSET,
) -> Response[
    Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema
]:
    """Get list of collection's shares including all direct and indirect shares that were made by

     sharing collections that contain the collectionsharing collections that contain the collection
    Required roles:
     - can_read_shares

    Args:
        collection_id (str):
        include_automatic_approval_share (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        include_automatic_approval_share=include_automatic_approval_share,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_automatic_approval_share: bool | Unset = UNSET,
) -> (
    Any
    | GetCollectionsByCollectionIdSharesAllResponseDefault
    | SharesElasticSchema
    | None
):
    """Get list of collection's shares including all direct and indirect shares that were made by

     sharing collections that contain the collectionsharing collections that contain the collection
    Required roles:
     - can_read_shares

    Args:
        collection_id (str):
        include_automatic_approval_share (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetCollectionsByCollectionIdSharesAllResponseDefault | SharesElasticSchema
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            include_automatic_approval_share=include_automatic_approval_share,
        )
    ).parsed
