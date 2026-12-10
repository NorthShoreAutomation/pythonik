from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_face_recognition_persons_response_default import (
    GetFaceRecognitionPersonsResponseDefault,
)
from ...models.person_list_schema import PersonListSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    scroll: bool | Unset = UNSET,
    scroll_id: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    name: str | Unset = UNSET,
    status_in: str | Unset = UNSET,
    has_name: bool | Unset = UNSET,
    has_match_targets: bool | Unset = UNSET,
    ids: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["per_page"] = per_page

    params["page"] = page

    params["scroll"] = scroll

    params["scroll_id"] = scroll_id

    params["sort"] = sort

    params["status"] = status

    params["name"] = name

    params["status_in"] = status_in

    params["has_name"] = has_name

    params["has_match_targets"] = has_match_targets

    params["ids"] = ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/face_recognition/persons/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema:
    if response.status_code == 200:
        response_200 = PersonListSchema.from_dict(response.json())

        return response_200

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

    response_default = GetFaceRecognitionPersonsResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema]:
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
    page: int | Unset = UNSET,
    scroll: bool | Unset = UNSET,
    scroll_id: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    name: str | Unset = UNSET,
    status_in: str | Unset = UNSET,
    has_name: bool | Unset = UNSET,
    has_match_targets: bool | Unset = UNSET,
    ids: str | Unset = UNSET,
) -> Response[Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema]:
    """Get all persons


    Required roles:
     - can_read_person

    Args:
        per_page (int | Unset):
        page (int | Unset):
        scroll (bool | Unset):
        scroll_id (str | Unset):
        sort (str | Unset):
        status (str | Unset):
        name (str | Unset):
        status_in (str | Unset):
        has_name (bool | Unset):
        has_match_targets (bool | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        page=page,
        scroll=scroll,
        scroll_id=scroll_id,
        sort=sort,
        status=status,
        name=name,
        status_in=status_in,
        has_name=has_name,
        has_match_targets=has_match_targets,
        ids=ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    scroll: bool | Unset = UNSET,
    scroll_id: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    name: str | Unset = UNSET,
    status_in: str | Unset = UNSET,
    has_name: bool | Unset = UNSET,
    has_match_targets: bool | Unset = UNSET,
    ids: str | Unset = UNSET,
) -> Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema | None:
    """Get all persons


    Required roles:
     - can_read_person

    Args:
        per_page (int | Unset):
        page (int | Unset):
        scroll (bool | Unset):
        scroll_id (str | Unset):
        sort (str | Unset):
        status (str | Unset):
        name (str | Unset):
        status_in (str | Unset):
        has_name (bool | Unset):
        has_match_targets (bool | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema
    """

    return sync_detailed(
        client=client,
        per_page=per_page,
        page=page,
        scroll=scroll,
        scroll_id=scroll_id,
        sort=sort,
        status=status,
        name=name,
        status_in=status_in,
        has_name=has_name,
        has_match_targets=has_match_targets,
        ids=ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    scroll: bool | Unset = UNSET,
    scroll_id: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    name: str | Unset = UNSET,
    status_in: str | Unset = UNSET,
    has_name: bool | Unset = UNSET,
    has_match_targets: bool | Unset = UNSET,
    ids: str | Unset = UNSET,
) -> Response[Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema]:
    """Get all persons


    Required roles:
     - can_read_person

    Args:
        per_page (int | Unset):
        page (int | Unset):
        scroll (bool | Unset):
        scroll_id (str | Unset):
        sort (str | Unset):
        status (str | Unset):
        name (str | Unset):
        status_in (str | Unset):
        has_name (bool | Unset):
        has_match_targets (bool | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        page=page,
        scroll=scroll,
        scroll_id=scroll_id,
        sort=sort,
        status=status,
        name=name,
        status_in=status_in,
        has_name=has_name,
        has_match_targets=has_match_targets,
        ids=ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    scroll: bool | Unset = UNSET,
    scroll_id: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    name: str | Unset = UNSET,
    status_in: str | Unset = UNSET,
    has_name: bool | Unset = UNSET,
    has_match_targets: bool | Unset = UNSET,
    ids: str | Unset = UNSET,
) -> Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema | None:
    """Get all persons


    Required roles:
     - can_read_person

    Args:
        per_page (int | Unset):
        page (int | Unset):
        scroll (bool | Unset):
        scroll_id (str | Unset):
        sort (str | Unset):
        status (str | Unset):
        name (str | Unset):
        status_in (str | Unset):
        has_name (bool | Unset):
        has_match_targets (bool | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetFaceRecognitionPersonsResponseDefault | PersonListSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            per_page=per_page,
            page=page,
            scroll=scroll,
            scroll_id=scroll_id,
            sort=sort,
            status=status,
            name=name,
            status_in=status_in,
            has_name=has_name,
            has_match_targets=has_match_targets,
            ids=ids,
        )
    ).parsed
