from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.put_search_criteria_content_views_by_view_id_response_default import (
    PutSearchCriteriaContentViewsByViewIdResponseDefault,
)
from ...models.search_metadata_values_batch_schema import (
    SearchMetadataValuesBatchSchema,
)
from ...types import Response


def _get_kwargs(
    view_id: str,
    *,
    body: SearchMetadataValuesBatchSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/search_criteria/content/views/{view_id}/".format(
            view_id=quote(str(view_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PutSearchCriteriaContentViewsByViewIdResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    response_default = PutSearchCriteriaContentViewsByViewIdResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PutSearchCriteriaContentViewsByViewIdResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchMetadataValuesBatchSchema,
) -> Response[Any | PutSearchCriteriaContentViewsByViewIdResponseDefault]:
    """Edit view metadata values for the results of a search.


    Required roles:
     - can_search
    - can_write_metadata_values

    Args:
        view_id (str):
        body (SearchMetadataValuesBatchSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutSearchCriteriaContentViewsByViewIdResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchMetadataValuesBatchSchema,
) -> Any | PutSearchCriteriaContentViewsByViewIdResponseDefault | None:
    """Edit view metadata values for the results of a search.


    Required roles:
     - can_search
    - can_write_metadata_values

    Args:
        view_id (str):
        body (SearchMetadataValuesBatchSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutSearchCriteriaContentViewsByViewIdResponseDefault
    """

    return sync_detailed(
        view_id=view_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchMetadataValuesBatchSchema,
) -> Response[Any | PutSearchCriteriaContentViewsByViewIdResponseDefault]:
    """Edit view metadata values for the results of a search.


    Required roles:
     - can_search
    - can_write_metadata_values

    Args:
        view_id (str):
        body (SearchMetadataValuesBatchSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutSearchCriteriaContentViewsByViewIdResponseDefault]
    """

    kwargs = _get_kwargs(
        view_id=view_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    view_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchMetadataValuesBatchSchema,
) -> Any | PutSearchCriteriaContentViewsByViewIdResponseDefault | None:
    """Edit view metadata values for the results of a search.


    Required roles:
     - can_search
    - can_write_metadata_values

    Args:
        view_id (str):
        body (SearchMetadataValuesBatchSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutSearchCriteriaContentViewsByViewIdResponseDefault
    """

    return (
        await asyncio_detailed(
            view_id=view_id,
            client=client,
            body=body,
        )
    ).parsed
