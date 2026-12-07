from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.collection_keyframe_schema import CollectionKeyframeSchema
from ...models.collection_keyframe_update_schema import CollectionKeyframeUpdateSchema
from ...models.put_collections_by_collection_id_keyframes_by_keyframe_id_response_default import (
    PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    collection_id: str,
    keyframe_id: str,
    *,
    body: CollectionKeyframeUpdateSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/collections/{collection_id}/keyframes/{keyframe_id}/".format(
            collection_id=quote(str(collection_id), safe=""),
            keyframe_id=quote(str(keyframe_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
):
    if response.status_code == 200:
        response_200 = CollectionKeyframeSchema.from_dict(response.json())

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

    response_default = (
        PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    keyframe_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionKeyframeUpdateSchema,
) -> Response[
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
]:
    """Update keyframe information


    Required roles:
     - can_write_keyframes

    Args:
        collection_id (str):
        keyframe_id (str):
        body (CollectionKeyframeUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CollectionKeyframeSchema | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        keyframe_id=keyframe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    keyframe_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionKeyframeUpdateSchema,
) -> (
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
    | None
):
    """Update keyframe information


    Required roles:
     - can_write_keyframes

    Args:
        collection_id (str):
        keyframe_id (str):
        body (CollectionKeyframeUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CollectionKeyframeSchema | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
    """

    return sync_detailed(
        collection_id=collection_id,
        keyframe_id=keyframe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    keyframe_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionKeyframeUpdateSchema,
) -> Response[
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
]:
    """Update keyframe information


    Required roles:
     - can_write_keyframes

    Args:
        collection_id (str):
        keyframe_id (str):
        body (CollectionKeyframeUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CollectionKeyframeSchema | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        keyframe_id=keyframe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    keyframe_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CollectionKeyframeUpdateSchema,
) -> (
    Any
    | CollectionKeyframeSchema
    | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
    | None
):
    """Update keyframe information


    Required roles:
     - can_write_keyframes

    Args:
        collection_id (str):
        keyframe_id (str):
        body (CollectionKeyframeUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CollectionKeyframeSchema | PutCollectionsByCollectionIdKeyframesByKeyframeIdResponseDefault
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            keyframe_id=keyframe_id,
            client=client,
            body=body,
        )
    ).parsed
