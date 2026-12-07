from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.post_projects_response_default import PostProjectsResponseDefault
from ...models.project_create_schema import ProjectCreateSchema
from ...models.project_schema import ProjectSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProjectCreateSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["low_priority_indexing"] = low_priority_indexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PostProjectsResponseDefault | ProjectSchema:
    if response.status_code == 201:
        response_201 = ProjectSchema.from_dict(response.json())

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

    response_default = PostProjectsResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PostProjectsResponseDefault | ProjectSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreateSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostProjectsResponseDefault | ProjectSchema]:
    """Create a new project


    Required roles:
     - can_create_projects

    Args:
        low_priority_indexing (bool | Unset):
        body (ProjectCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostProjectsResponseDefault | ProjectSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreateSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostProjectsResponseDefault | ProjectSchema | None:
    """Create a new project


    Required roles:
     - can_create_projects

    Args:
        low_priority_indexing (bool | Unset):
        body (ProjectCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostProjectsResponseDefault | ProjectSchema
    """

    return sync_detailed(
        client=client,
        body=body,
        low_priority_indexing=low_priority_indexing,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreateSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Response[Any | PostProjectsResponseDefault | ProjectSchema]:
    """Create a new project


    Required roles:
     - can_create_projects

    Args:
        low_priority_indexing (bool | Unset):
        body (ProjectCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PostProjectsResponseDefault | ProjectSchema]
    """

    kwargs = _get_kwargs(
        body=body,
        low_priority_indexing=low_priority_indexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreateSchema,
    low_priority_indexing: bool | Unset = UNSET,
) -> Any | PostProjectsResponseDefault | ProjectSchema | None:
    """Create a new project


    Required roles:
     - can_create_projects

    Args:
        low_priority_indexing (bool | Unset):
        body (ProjectCreateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PostProjectsResponseDefault | ProjectSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            low_priority_indexing=low_priority_indexing,
        )
    ).parsed
