from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_groups_by_group_id_reindex_response_default import (
    PostGroupsByGroupIdReindexResponseDefault,
)
from ...models.reindex_group_schema import ReindexGroupSchema
from ...models.reindex_job_schema import ReindexJobSchema
from ...types import Response


def _get_kwargs(
    group_id: str,
    *,
    body: ReindexGroupSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/groups/{group_id}/reindex/".format(
            group_id=quote(str(group_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema:
    if response.status_code == 201:
        response_201 = ReindexJobSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PostGroupsByGroupIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexGroupSchema,
) -> Response[Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema]:
    """Reindex a particular group by id


    Required roles:
     - can_reindex_groups

    Args:
        group_id (str):
        body (ReindexGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexGroupSchema,
) -> Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema | None:
    """Reindex a particular group by id


    Required roles:
     - can_reindex_groups

    Args:
        group_id (str):
        body (ReindexGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexGroupSchema,
) -> Response[Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema]:
    """Reindex a particular group by id


    Required roles:
     - can_reindex_groups

    Args:
        group_id (str):
        body (ReindexGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexGroupSchema,
) -> Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema | None:
    """Reindex a particular group by id


    Required roles:
     - can_reindex_groups

    Args:
        group_id (str):
        body (ReindexGroupSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostGroupsByGroupIdReindexResponseDefault | ReindexJobSchema
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
        )
    ).parsed
