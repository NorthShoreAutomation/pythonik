from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.cleanup_finding_list_schema import CleanupFindingListSchema
from ...models.get_face_recognition_cleanup_runs_by_run_id_findings_response_default import (
    GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    kind: str | Unset = UNSET,
    action: str | Unset = UNSET,
    person_id: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["kind"] = kind

    params["action"] = action

    params["person_id"] = person_id

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/face_recognition/cleanup/runs/{run_id}/findings/".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
):
    if response.status_code == 200:
        response_200 = CleanupFindingListSchema.from_dict(response.json())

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
        GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    action: str | Unset = UNSET,
    person_id: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
]:
    """List the findings of a persons clean-up run


    Required roles:
     - can_read_person

    Args:
        run_id (str):
        kind (str | Unset):
        action (str | Unset):
        person_id (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupFindingListSchema | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        kind=kind,
        action=action,
        person_id=person_id,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    action: str | Unset = UNSET,
    person_id: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> (
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
    | None
):
    """List the findings of a persons clean-up run


    Required roles:
     - can_read_person

    Args:
        run_id (str):
        kind (str | Unset):
        action (str | Unset):
        person_id (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupFindingListSchema | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        kind=kind,
        action=action,
        person_id=person_id,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    action: str | Unset = UNSET,
    person_id: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
]:
    """List the findings of a persons clean-up run


    Required roles:
     - can_read_person

    Args:
        run_id (str):
        kind (str | Unset):
        action (str | Unset):
        person_id (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupFindingListSchema | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        kind=kind,
        action=action,
        person_id=person_id,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    action: str | Unset = UNSET,
    person_id: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> (
    Any
    | CleanupFindingListSchema
    | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
    | None
):
    """List the findings of a persons clean-up run


    Required roles:
     - can_read_person

    Args:
        run_id (str):
        kind (str | Unset):
        action (str | Unset):
        person_id (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupFindingListSchema | GetFaceRecognitionCleanupRunsByRunIdFindingsResponseDefault
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            kind=kind,
            action=action,
            person_id=person_id,
            page=page,
            per_page=per_page,
        )
    ).parsed
