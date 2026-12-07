from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.get_assets_by_asset_id_proxies_by_proxy_id_imgproxy_url_response_default import (
    GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault,
)
from ...models.imgproxy_url_schema import ImgproxyURLSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    proxy_id: str,
    *,
    rs: str | Unset = UNSET,
    w: int | Unset = UNSET,
    h: int | Unset = UNSET,
    q: int | Unset = UNSET,
    f: str | Unset = UNSET,
    g: str | Unset = UNSET,
    att: str | Unset = UNSET,
    fn: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["rs"] = rs

    params["w"] = w

    params["h"] = h

    params["q"] = q

    params["f"] = f

    params["g"] = g

    params["att"] = att

    params["fn"] = fn

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/assets/{asset_id}/proxies/{proxy_id}/imgproxy_url/".format(
            asset_id=quote(str(asset_id), safe=""),
            proxy_id=quote(str(proxy_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
):
    if response.status_code == 200:
        response_200 = ImgproxyURLSchema.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if response.status_code == 501:
        response_501 = cast(Any, None)
        return response_501

    response_default = (
        GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault.from_dict(
            response.json()
        )
    )

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: str,
    proxy_id: str,
    *,
    client: AuthenticatedClient | Client,
    rs: str | Unset = UNSET,
    w: int | Unset = UNSET,
    h: int | Unset = UNSET,
    q: int | Unset = UNSET,
    f: str | Unset = UNSET,
    g: str | Unset = UNSET,
    att: str | Unset = UNSET,
    fn: str | Unset = UNSET,
) -> Response[
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
]:
    r"""Get an imgproxy URL for an asset's proxy

     <br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset
    history.<br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset history.
    Required roles:
     - can_read_proxies
    - can_create_derivatives

    Args:
        asset_id (str):
        proxy_id (str):
        rs (str | Unset):
        w (int | Unset):
        h (int | Unset):
        q (int | Unset):
        f (str | Unset):
        g (str | Unset):
        att (str | Unset):
        fn (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault | ImgproxyURLSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        proxy_id=proxy_id,
        rs=rs,
        w=w,
        h=h,
        q=q,
        f=f,
        g=g,
        att=att,
        fn=fn,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    proxy_id: str,
    *,
    client: AuthenticatedClient | Client,
    rs: str | Unset = UNSET,
    w: int | Unset = UNSET,
    h: int | Unset = UNSET,
    q: int | Unset = UNSET,
    f: str | Unset = UNSET,
    g: str | Unset = UNSET,
    att: str | Unset = UNSET,
    fn: str | Unset = UNSET,
) -> (
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
    | None
):
    r"""Get an imgproxy URL for an asset's proxy

     <br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset
    history.<br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset history.
    Required roles:
     - can_read_proxies
    - can_create_derivatives

    Args:
        asset_id (str):
        proxy_id (str):
        rs (str | Unset):
        w (int | Unset):
        h (int | Unset):
        q (int | Unset):
        f (str | Unset):
        g (str | Unset):
        att (str | Unset):
        fn (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault | ImgproxyURLSchema
    """

    return sync_detailed(
        asset_id=asset_id,
        proxy_id=proxy_id,
        client=client,
        rs=rs,
        w=w,
        h=h,
        q=q,
        f=f,
        g=g,
        att=att,
        fn=fn,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    proxy_id: str,
    *,
    client: AuthenticatedClient | Client,
    rs: str | Unset = UNSET,
    w: int | Unset = UNSET,
    h: int | Unset = UNSET,
    q: int | Unset = UNSET,
    f: str | Unset = UNSET,
    g: str | Unset = UNSET,
    att: str | Unset = UNSET,
    fn: str | Unset = UNSET,
) -> Response[
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
]:
    r"""Get an imgproxy URL for an asset's proxy

     <br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset
    history.<br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset history.
    Required roles:
     - can_read_proxies
    - can_create_derivatives

    Args:
        asset_id (str):
        proxy_id (str):
        rs (str | Unset):
        w (int | Unset):
        h (int | Unset):
        q (int | Unset):
        f (str | Unset):
        g (str | Unset):
        att (str | Unset):
        fn (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault | ImgproxyURLSchema]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        proxy_id=proxy_id,
        rs=rs,
        w=w,
        h=h,
        q=q,
        f=f,
        g=g,
        att=att,
        fn=fn,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    proxy_id: str,
    *,
    client: AuthenticatedClient | Client,
    rs: str | Unset = UNSET,
    w: int | Unset = UNSET,
    h: int | Unset = UNSET,
    q: int | Unset = UNSET,
    f: str | Unset = UNSET,
    g: str | Unset = UNSET,
    att: str | Unset = UNSET,
    fn: str | Unset = UNSET,
) -> (
    Any
    | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault
    | ImgproxyURLSchema
    | None
):
    r"""Get an imgproxy URL for an asset's proxy

     <br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset
    history.<br/>Returns a signed imgproxy URL that resizes or converts this image proxy. Each query
    parameter<br/>is one imgproxy processing option, written as in imgproxy URLs with \":\" between
    its<br/>arguments: ?rs=fill:300:200&g=sm&q=80 becomes rs:fill:300:200/g:sm/q:80. Parameters
    are<br/>applied in order. Every option is described at
    https://docs.imgproxy.net/usage/processing,<br/>and this system accepts those on its allowlist. It
    needs the can_create_derivatives role.<br/>Asking for an attachment (att=1) makes it a download: the
    same permissions apply as for<br/>downloading the proxy, and it's recorded in the asset history.
    Required roles:
     - can_read_proxies
    - can_create_derivatives

    Args:
        asset_id (str):
        proxy_id (str):
        rs (str | Unset):
        w (int | Unset):
        h (int | Unset):
        q (int | Unset):
        f (str | Unset):
        g (str | Unset):
        att (str | Unset):
        fn (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetAssetsByAssetIdProxiesByProxyIdImgproxyUrlResponseDefault | ImgproxyURLSchema
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            proxy_id=proxy_id,
            client=client,
            rs=rs,
            w=w,
            h=h,
            q=q,
            f=f,
            g=g,
            att=att,
            fn=fn,
        )
    ).parsed
