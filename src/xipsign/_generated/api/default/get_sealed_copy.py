from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_sealed_copy_xip_version import GetSealedCopyXipVersion
from ...models.sealed_copy_download import SealedCopyDownload
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    xip_version: GetSealedCopyXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/envelopes/{id}/sealed-copy".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SealedCopyDownload | None:
    if response.status_code == 200:
        response_200 = SealedCopyDownload.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SealedCopyDownload]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    xip_version: GetSealedCopyXipVersion | Unset = UNSET,
) -> Response[Error | SealedCopyDownload]:
    """Retrieve an envelope's sealed copy

     Answers a link to download the sealed copy of a completed envelope of the key's org and environment,
    with its size_bytes and sha256, which the downloaded file is checked against. The file is one PDF:
    the signed document, then the pages of any file a signer attached, then its certificate of
    completion as its last pages. The link is good until expires_at and stops at once if the key is
    revoked. An envelope that is not completed answers conflict, and any other answers not_found.

    Args:
        id (str):
        xip_version (GetSealedCopyXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SealedCopyDownload]
    """

    kwargs = _get_kwargs(
        id=id,
        xip_version=xip_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    xip_version: GetSealedCopyXipVersion | Unset = UNSET,
) -> Error | SealedCopyDownload | None:
    """Retrieve an envelope's sealed copy

     Answers a link to download the sealed copy of a completed envelope of the key's org and environment,
    with its size_bytes and sha256, which the downloaded file is checked against. The file is one PDF:
    the signed document, then the pages of any file a signer attached, then its certificate of
    completion as its last pages. The link is good until expires_at and stops at once if the key is
    revoked. An envelope that is not completed answers conflict, and any other answers not_found.

    Args:
        id (str):
        xip_version (GetSealedCopyXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SealedCopyDownload
    """

    return sync_detailed(
        id=id,
        client=client,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    xip_version: GetSealedCopyXipVersion | Unset = UNSET,
) -> Response[Error | SealedCopyDownload]:
    """Retrieve an envelope's sealed copy

     Answers a link to download the sealed copy of a completed envelope of the key's org and environment,
    with its size_bytes and sha256, which the downloaded file is checked against. The file is one PDF:
    the signed document, then the pages of any file a signer attached, then its certificate of
    completion as its last pages. The link is good until expires_at and stops at once if the key is
    revoked. An envelope that is not completed answers conflict, and any other answers not_found.

    Args:
        id (str):
        xip_version (GetSealedCopyXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SealedCopyDownload]
    """

    kwargs = _get_kwargs(
        id=id,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    xip_version: GetSealedCopyXipVersion | Unset = UNSET,
) -> Error | SealedCopyDownload | None:
    """Retrieve an envelope's sealed copy

     Answers a link to download the sealed copy of a completed envelope of the key's org and environment,
    with its size_bytes and sha256, which the downloaded file is checked against. The file is one PDF:
    the signed document, then the pages of any file a signer attached, then its certificate of
    completion as its last pages. The link is good until expires_at and stops at once if the key is
    revoked. An envelope that is not completed answers conflict, and any other answers not_found.

    Args:
        id (str):
        xip_version (GetSealedCopyXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SealedCopyDownload
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            xip_version=xip_version,
        )
    ).parsed
