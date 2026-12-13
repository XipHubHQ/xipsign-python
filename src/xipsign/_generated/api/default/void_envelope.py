from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envelope_voided import EnvelopeVoided
from ...models.error import Error
from ...models.void_envelope_xip_version import VoidEnvelopeXipVersion
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    idempotency_key: str,
    xip_version: VoidEnvelopeXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/envelopes/{id}/void".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvelopeVoided | Error | None:
    if response.status_code == 200:
        response_200 = EnvelopeVoided.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[EnvelopeVoided | Error]:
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
    idempotency_key: str,
    xip_version: VoidEnvelopeXipVersion | Unset = UNSET,
) -> Response[EnvelopeVoided | Error]:
    """Void an envelope

     A request sent again within 24 hours with the same Idempotency-Key is answered with the first
    response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (VoidEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeVoided | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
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
    idempotency_key: str,
    xip_version: VoidEnvelopeXipVersion | Unset = UNSET,
) -> EnvelopeVoided | Error | None:
    """Void an envelope

     A request sent again within 24 hours with the same Idempotency-Key is answered with the first
    response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (VoidEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeVoided | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    xip_version: VoidEnvelopeXipVersion | Unset = UNSET,
) -> Response[EnvelopeVoided | Error]:
    """Void an envelope

     A request sent again within 24 hours with the same Idempotency-Key is answered with the first
    response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (VoidEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeVoided | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    xip_version: VoidEnvelopeXipVersion | Unset = UNSET,
) -> EnvelopeVoided | Error | None:
    """Void an envelope

     A request sent again within 24 hours with the same Idempotency-Key is answered with the first
    response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (VoidEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeVoided | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            idempotency_key=idempotency_key,
            xip_version=xip_version,
        )
    ).parsed
