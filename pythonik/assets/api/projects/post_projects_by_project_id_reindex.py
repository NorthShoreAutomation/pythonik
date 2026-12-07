from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_projects_by_project_id_reindex_response_default import (
    PostProjectsByProjectIdReindexResponseDefault,
)
from ...models.reindex_project_schema import ReindexProjectSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: str,
    *,
    body: ReindexProjectSchema,
    index_immediately: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["index_immediately"] = index_immediately

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects/{project_id}/reindex/".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostProjectsByProjectIdReindexResponseDefault:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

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

    response_default = PostProjectsByProjectIdReindexResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostProjectsByProjectIdReindexResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexProjectSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostProjectsByProjectIdReindexResponseDefault]:
    """Reindex the project


    Required roles:
     - can_reindex_projects

    Args:
        project_id (str):
        index_immediately (bool | Unset):
        body (ReindexProjectSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostProjectsByProjectIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexProjectSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostProjectsByProjectIdReindexResponseDefault | None:
    """Reindex the project


    Required roles:
     - can_reindex_projects

    Args:
        project_id (str):
        index_immediately (bool | Unset):
        body (ReindexProjectSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostProjectsByProjectIdReindexResponseDefault
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
        index_immediately=index_immediately,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexProjectSchema,
    index_immediately: bool | Unset = UNSET,
) -> Response[Any | PostProjectsByProjectIdReindexResponseDefault]:
    """Reindex the project


    Required roles:
     - can_reindex_projects

    Args:
        project_id (str):
        index_immediately (bool | Unset):
        body (ReindexProjectSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostProjectsByProjectIdReindexResponseDefault]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        index_immediately=index_immediately,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReindexProjectSchema,
    index_immediately: bool | Unset = UNSET,
) -> Any | PostProjectsByProjectIdReindexResponseDefault | None:
    """Reindex the project


    Required roles:
     - can_reindex_projects

    Args:
        project_id (str):
        index_immediately (bool | Unset):
        body (ReindexProjectSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostProjectsByProjectIdReindexResponseDefault
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
            index_immediately=index_immediately,
        )
    ).parsed
