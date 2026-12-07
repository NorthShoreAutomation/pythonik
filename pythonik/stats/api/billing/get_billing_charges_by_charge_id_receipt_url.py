from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.billing_receipt_schema import BillingReceiptSchema
from ...models.get_billing_charges_by_charge_id_receipt_url_response_default import (
    GetBillingChargesByChargeIdReceiptUrlResponseDefault,
)
from ...types import Response


def _get_kwargs(
    charge_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/billing/charges/{charge_id}/receipt_url/".format(
            charge_id=quote(str(charge_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault:
    if response.status_code == 200:
        response_200 = BillingReceiptSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 408:
        response_408 = cast(Any, None)
        return response_408

    response_default = GetBillingChargesByChargeIdReceiptUrlResponseDefault.from_dict(
        response.json()
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    charge_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault
]:
    """Returns billing receipt


    Required roles:
     - can_read_billing

    Args:
        charge_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault]
    """

    kwargs = _get_kwargs(
        charge_id=charge_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    charge_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | BillingReceiptSchema
    | GetBillingChargesByChargeIdReceiptUrlResponseDefault
    | None
):
    """Returns billing receipt


    Required roles:
     - can_read_billing

    Args:
        charge_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault
    """

    return sync_detailed(
        charge_id=charge_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    charge_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault
]:
    """Returns billing receipt


    Required roles:
     - can_read_billing

    Args:
        charge_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault]
    """

    kwargs = _get_kwargs(
        charge_id=charge_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    charge_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    Any
    | BillingReceiptSchema
    | GetBillingChargesByChargeIdReceiptUrlResponseDefault
    | None
):
    """Returns billing receipt


    Required roles:
     - can_read_billing

    Args:
        charge_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingReceiptSchema | GetBillingChargesByChargeIdReceiptUrlResponseDefault
    """

    return (
        await asyncio_detailed(
            charge_id=charge_id,
            client=client,
        )
    ).parsed
