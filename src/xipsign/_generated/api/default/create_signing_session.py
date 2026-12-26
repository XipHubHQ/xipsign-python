from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_signing_session import CreateSigningSession
from ...models.create_signing_session_xip_version import CreateSigningSessionXipVersion
from ...models.error import Error
from ...models.signing_session import SigningSession
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: CreateSigningSession,
    idempotency_key: str,
    xip_version: CreateSigningSessionXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/envelopes/{id}/signing-sessions".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SigningSession | None:
    if response.status_code == 201:
        response_201 = SigningSession.from_dict(response.json())

        return response_201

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

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 415:
        response_415 = Error.from_dict(response.json())

        return response_415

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
) -> Response[Error | SigningSession]:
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
    body: CreateSigningSession,
    idempotency_key: str,
    xip_version: CreateSigningSessionXipVersion | Unset = UNSET,
) -> Response[Error | SigningSession]:
    """Create a signing session

     Makes a session for a signer whose turn has come, in an envelope that is open, and answers with the
    embed_url to frame at origin: it opens once, until expires_at. A signer who signs in person, whose
    recipient names a host_email, has no signing session: the host's link opens their page, and the
    request answers invalid_request. At most 50 sessions are made for a signer in an envelope; past
    that, 409 conflict. A request sent again within 24 hours with the same Idempotency-Key and body is
    answered with the first response and its X-Request-Id, embed_url null. At each end it shows, the
    frame posts {"type":"xipsign.signing.ended","session_id","envelope_id","outcome"} to window.parent,
    targeted at origin, with outcome one of signed, approved, declined, handed_off, expired, closed,
    not_your_turn, code_locked, gone, envelope_id null on gone. Check the message's origin and its
    source frame, and take the signed webhook as the outcome: the message carries no proof.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateSigningSessionXipVersion | Unset):
        body (CreateSigningSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningSession]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: CreateSigningSession,
    idempotency_key: str,
    xip_version: CreateSigningSessionXipVersion | Unset = UNSET,
) -> Error | SigningSession | None:
    """Create a signing session

     Makes a session for a signer whose turn has come, in an envelope that is open, and answers with the
    embed_url to frame at origin: it opens once, until expires_at. A signer who signs in person, whose
    recipient names a host_email, has no signing session: the host's link opens their page, and the
    request answers invalid_request. At most 50 sessions are made for a signer in an envelope; past
    that, 409 conflict. A request sent again within 24 hours with the same Idempotency-Key and body is
    answered with the first response and its X-Request-Id, embed_url null. At each end it shows, the
    frame posts {"type":"xipsign.signing.ended","session_id","envelope_id","outcome"} to window.parent,
    targeted at origin, with outcome one of signed, approved, declined, handed_off, expired, closed,
    not_your_turn, code_locked, gone, envelope_id null on gone. Check the message's origin and its
    source frame, and take the signed webhook as the outcome: the message carries no proof.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateSigningSessionXipVersion | Unset):
        body (CreateSigningSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningSession
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateSigningSession,
    idempotency_key: str,
    xip_version: CreateSigningSessionXipVersion | Unset = UNSET,
) -> Response[Error | SigningSession]:
    """Create a signing session

     Makes a session for a signer whose turn has come, in an envelope that is open, and answers with the
    embed_url to frame at origin: it opens once, until expires_at. A signer who signs in person, whose
    recipient names a host_email, has no signing session: the host's link opens their page, and the
    request answers invalid_request. At most 50 sessions are made for a signer in an envelope; past
    that, 409 conflict. A request sent again within 24 hours with the same Idempotency-Key and body is
    answered with the first response and its X-Request-Id, embed_url null. At each end it shows, the
    frame posts {"type":"xipsign.signing.ended","session_id","envelope_id","outcome"} to window.parent,
    targeted at origin, with outcome one of signed, approved, declined, handed_off, expired, closed,
    not_your_turn, code_locked, gone, envelope_id null on gone. Check the message's origin and its
    source frame, and take the signed webhook as the outcome: the message carries no proof.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateSigningSessionXipVersion | Unset):
        body (CreateSigningSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningSession]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateSigningSession,
    idempotency_key: str,
    xip_version: CreateSigningSessionXipVersion | Unset = UNSET,
) -> Error | SigningSession | None:
    """Create a signing session

     Makes a session for a signer whose turn has come, in an envelope that is open, and answers with the
    embed_url to frame at origin: it opens once, until expires_at. A signer who signs in person, whose
    recipient names a host_email, has no signing session: the host's link opens their page, and the
    request answers invalid_request. At most 50 sessions are made for a signer in an envelope; past
    that, 409 conflict. A request sent again within 24 hours with the same Idempotency-Key and body is
    answered with the first response and its X-Request-Id, embed_url null. At each end it shows, the
    frame posts {"type":"xipsign.signing.ended","session_id","envelope_id","outcome"} to window.parent,
    targeted at origin, with outcome one of signed, approved, declined, handed_off, expired, closed,
    not_your_turn, code_locked, gone, envelope_id null on gone. Check the message's origin and its
    source frame, and take the signed webhook as the outcome: the message carries no proof.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateSigningSessionXipVersion | Unset):
        body (CreateSigningSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningSession
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            xip_version=xip_version,
        )
    ).parsed
