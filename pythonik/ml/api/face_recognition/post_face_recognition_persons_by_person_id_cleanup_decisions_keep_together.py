from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.keep_together_decision_schema import KeepTogetherDecisionSchema
from ...models.person_review_decision_schema import PersonReviewDecisionSchema
from ...models.post_face_recognition_persons_by_person_id_cleanup_decisions_keep_together_response_default import (
    PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    person_id: str,
    *,
    body: KeepTogetherDecisionSchema | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/face_recognition/persons/{person_id}/cleanup/decisions/keep_together/".format(
            person_id=quote(str(person_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
):
    if response.status_code == 201:
        response_201 = PersonReviewDecisionSchema.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    response_default = PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    person_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepTogetherDecisionSchema | Unset = UNSET,
) -> Response[
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
]:
    """Decide that a split suspect is one human: the same split is not proposed again


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        body (KeepTogetherDecisionSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PersonReviewDecisionSchema | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault]
    """

    kwargs = _get_kwargs(
        person_id=person_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    person_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepTogetherDecisionSchema | Unset = UNSET,
) -> (
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
    | None
):
    """Decide that a split suspect is one human: the same split is not proposed again


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        body (KeepTogetherDecisionSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PersonReviewDecisionSchema | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
    """

    return sync_detailed(
        person_id=person_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    person_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepTogetherDecisionSchema | Unset = UNSET,
) -> Response[
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
]:
    """Decide that a split suspect is one human: the same split is not proposed again


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        body (KeepTogetherDecisionSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PersonReviewDecisionSchema | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault]
    """

    kwargs = _get_kwargs(
        person_id=person_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    person_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepTogetherDecisionSchema | Unset = UNSET,
) -> (
    Any
    | PersonReviewDecisionSchema
    | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
    | None
):
    """Decide that a split suspect is one human: the same split is not proposed again


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        body (KeepTogetherDecisionSchema | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PersonReviewDecisionSchema | PostFaceRecognitionPersonsByPersonIdCleanupDecisionsKeepTogetherResponseDefault
    """

    return (
        await asyncio_detailed(
            person_id=person_id,
            client=client,
            body=body,
        )
    ).parsed
