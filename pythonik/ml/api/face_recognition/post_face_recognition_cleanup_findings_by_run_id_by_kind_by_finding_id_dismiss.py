from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.cleanup_finding_schema import CleanupFindingSchema
from ...models.post_face_recognition_cleanup_findings_by_run_id_by_kind_by_finding_id_dismiss_response_default import (
    PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault,
)
from ...types import Response


def _get_kwargs(
    run_id: str,
    kind: str,
    finding_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/face_recognition/cleanup/findings/{run_id}/{kind}/{finding_id}/dismiss/".format(
            run_id=quote(str(run_id), safe=""),
            kind=quote(str(kind), safe=""),
            finding_id=quote(str(finding_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
):
    if response.status_code == 200:
        response_200 = CleanupFindingSchema.from_dict(response.json())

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

    response_default = PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: str,
    kind: str,
    finding_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
]:
    """Dismiss a clean-up finding without acting on it


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        run_id (str):
        kind (str):
        finding_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupFindingSchema | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        kind=kind,
        finding_id=finding_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    kind: str,
    finding_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
    | None
):
    """Dismiss a clean-up finding without acting on it


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        run_id (str):
        kind (str):
        finding_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupFindingSchema | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
    """

    return sync_detailed(
        run_id=run_id,
        kind=kind,
        finding_id=finding_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    kind: str,
    finding_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
]:
    """Dismiss a clean-up finding without acting on it


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        run_id (str):
        kind (str):
        finding_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupFindingSchema | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        kind=kind,
        finding_id=finding_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    kind: str,
    finding_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | CleanupFindingSchema
    | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
    | None
):
    """Dismiss a clean-up finding without acting on it


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        run_id (str):
        kind (str):
        finding_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupFindingSchema | PostFaceRecognitionCleanupFindingsByRunIdByKindByFindingIdDismissResponseDefault
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            kind=kind,
            finding_id=finding_id,
            client=client,
        )
    ).parsed
