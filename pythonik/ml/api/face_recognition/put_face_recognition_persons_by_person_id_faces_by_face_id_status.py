from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.face_status_update_schema import FaceStatusUpdateSchema
from ...models.person_by_asset_and_version_schema import PersonByAssetAndVersionSchema
from ...models.put_face_recognition_persons_by_person_id_faces_by_face_id_status_response_default import (
    PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault,
)
from ...types import Response


def _get_kwargs(
    person_id: str,
    face_id: str,
    *,
    body: FaceStatusUpdateSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/face_recognition/persons/{person_id}/faces/{face_id}/status/".format(
            person_id=quote(str(person_id), safe=""),
            face_id=quote(str(face_id), safe=""),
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
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
):
    if response.status_code == 200:
        response_200 = PersonByAssetAndVersionSchema.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    response_default = (
        PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    person_id: str,
    face_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FaceStatusUpdateSchema,
) -> Response[
    Any
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
]:
    """Set the status of one face of a person


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        face_id (str):
        body (FaceStatusUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PersonByAssetAndVersionSchema | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault]
    """

    kwargs = _get_kwargs(
        person_id=person_id,
        face_id=face_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    person_id: str,
    face_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FaceStatusUpdateSchema,
) -> (
    Any
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
    | None
):
    """Set the status of one face of a person


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        face_id (str):
        body (FaceStatusUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PersonByAssetAndVersionSchema | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
    """

    return sync_detailed(
        person_id=person_id,
        face_id=face_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    person_id: str,
    face_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FaceStatusUpdateSchema,
) -> Response[
    Any
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
]:
    """Set the status of one face of a person


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        face_id (str):
        body (FaceStatusUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PersonByAssetAndVersionSchema | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault]
    """

    kwargs = _get_kwargs(
        person_id=person_id,
        face_id=face_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    person_id: str,
    face_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FaceStatusUpdateSchema,
) -> (
    Any
    | PersonByAssetAndVersionSchema
    | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
    | None
):
    """Set the status of one face of a person


    Required roles:
     - can_delete_person
    - can_edit_person

    Args:
        person_id (str):
        face_id (str):
        body (FaceStatusUpdateSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PersonByAssetAndVersionSchema | PutFaceRecognitionPersonsByPersonIdFacesByFaceIdStatusResponseDefault
    """

    return (
        await asyncio_detailed(
            person_id=person_id,
            face_id=face_id,
            client=client,
            body=body,
        )
    ).parsed
