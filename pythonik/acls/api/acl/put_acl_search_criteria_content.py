from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.put_acl_search_criteria_content_response_default import (
    PutAclSearchCriteriaContentResponseDefault,
)
from ...models.search_create_bulk_ac_ls_schema import SearchCreateBulkACLsSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SearchCreateBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ignore_reindexing"] = ignore_reindexing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/acl/search_criteria/content/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PutAclSearchCriteriaContentResponseDefault:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    response_default = PutAclSearchCriteriaContentResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PutAclSearchCriteriaContentResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchCreateBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | PutAclSearchCriteriaContentResponseDefault]:
    """Create a new acl for the results of a search


    Required roles:
     - can_search
    - can_write_acls

    Args:
        ignore_reindexing (bool | Unset):
        body (SearchCreateBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutAclSearchCriteriaContentResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SearchCreateBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | PutAclSearchCriteriaContentResponseDefault | None:
    """Create a new acl for the results of a search


    Required roles:
     - can_search
    - can_write_acls

    Args:
        ignore_reindexing (bool | Unset):
        body (SearchCreateBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutAclSearchCriteriaContentResponseDefault
    """

    return sync_detailed(
        client=client,
        body=body,
        ignore_reindexing=ignore_reindexing,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SearchCreateBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Response[Any | PutAclSearchCriteriaContentResponseDefault]:
    """Create a new acl for the results of a search


    Required roles:
     - can_search
    - can_write_acls

    Args:
        ignore_reindexing (bool | Unset):
        body (SearchCreateBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PutAclSearchCriteriaContentResponseDefault]
    """

    kwargs = _get_kwargs(
        body=body,
        ignore_reindexing=ignore_reindexing,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SearchCreateBulkACLsSchema,
    ignore_reindexing: bool | Unset = UNSET,
) -> Any | PutAclSearchCriteriaContentResponseDefault | None:
    """Create a new acl for the results of a search


    Required roles:
     - can_search
    - can_write_acls

    Args:
        ignore_reindexing (bool | Unset):
        body (SearchCreateBulkACLsSchema):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PutAclSearchCriteriaContentResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            ignore_reindexing=ignore_reindexing,
        )
    ).parsed
