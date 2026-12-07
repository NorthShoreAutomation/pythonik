from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.cleanup_run_schema import CleanupRunSchema
from ...models.get_face_recognition_cleanup_runs_by_run_id_response_default import (
    GetFaceRecognitionCleanupRunsByRunIdResponseDefault,
)
from ...types import Response


def _get_kwargs(
    run_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/face_recognition/cleanup/runs/{run_id}/".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault:
    if response.status_code == 200:
        response_200 = CleanupRunSchema.from_dict(response.json())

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

    response_default = GetFaceRecognitionCleanupRunsByRunIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault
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
) -> Response[
    Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault
]:
    """One persons clean-up run with its counts and metrics


    Required roles:
     - can_read_person

    Args:
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault | None
):
    """One persons clean-up run with its counts and metrics


    Required roles:
     - can_read_person

    Args:
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault
]:
    """One persons clean-up run with its counts and metrics


    Required roles:
     - can_read_person

    Args:
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault | None
):
    """One persons clean-up run with its counts and metrics


    Required roles:
     - can_read_person

    Args:
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CleanupRunSchema | GetFaceRecognitionCleanupRunsByRunIdResponseDefault
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
        )
    ).parsed
