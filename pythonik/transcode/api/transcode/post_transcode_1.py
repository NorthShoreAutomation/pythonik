from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.job_schema import JobSchema
from ...models.post_transcode_1_response_default import PostTranscode1ResponseDefault
from ...models.transcode_request import TranscodeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: TranscodeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/transcode/",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | JobSchema | PostTranscode1ResponseDefault:
    if response.status_code == 201:
        response_201 = JobSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PostTranscode1ResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | JobSchema | PostTranscode1ResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TranscodeRequest | Unset = UNSET,
) -> Response[Any | JobSchema | PostTranscode1ResponseDefault]:
    """Starts a new transcode.


    Required roles:
     - can_write_transcode_jobs

    Args:
        body (TranscodeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JobSchema | PostTranscode1ResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TranscodeRequest | Unset = UNSET,
) -> Any | JobSchema | PostTranscode1ResponseDefault | None:
    """Starts a new transcode.


    Required roles:
     - can_write_transcode_jobs

    Args:
        body (TranscodeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JobSchema | PostTranscode1ResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TranscodeRequest | Unset = UNSET,
) -> Response[Any | JobSchema | PostTranscode1ResponseDefault]:
    """Starts a new transcode.


    Required roles:
     - can_write_transcode_jobs

    Args:
        body (TranscodeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JobSchema | PostTranscode1ResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TranscodeRequest | Unset = UNSET,
) -> Any | JobSchema | PostTranscode1ResponseDefault | None:
    """Starts a new transcode.


    Required roles:
     - can_write_transcode_jobs

    Args:
        body (TranscodeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JobSchema | PostTranscode1ResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
