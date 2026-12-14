from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_draft import CreateDraft
from ...models.create_draft_xip_version import CreateDraftXipVersion
from ...models.draft_created import DraftCreated
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateDraft,
    idempotency_key: str,
    xip_version: CreateDraftXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/drafts",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DraftCreated | Error | None:
    if response.status_code == 201:
        response_201 = DraftCreated.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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
) -> Response[DraftCreated | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDraft,
    idempotency_key: str,
    xip_version: CreateDraftXipVersion | Unset = UNSET,
) -> Response[DraftCreated | Error]:
    """Create a draft

     Reads each document from its url once and keeps it: an https link on a public host, answering 200
    with a PDF of at most 25 MiB whose SHA-256 is sha256. XipSign keeps its own copy of the document,
    which the signer is shown and which is sealed: the envelope's documents give that copy's size_bytes
    and sha256. A document is at most 2000 pages. One XipSign does not take answers invalid_request,
    whose details give its place as document and a reason: unreadable, signed, too_many_pages. Send the
    person to prepare_url, which opens the draft in the web app for sender_email, signed in and a member
    of the key's org: the first time before expires_at, and for that person alone after. The envelope
    they send has the draft's id and the key's mode, so getEnvelope and getSealedCopy read it and the
    org's webhooks of that mode are told of it. An org's drafts are limited: past the limit the answer
    is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours with the same
    Idempotency-Key and body is answered with the first response and its X-Request-Id, prepare_url null.

    Args:
        idempotency_key (str):
        xip_version (CreateDraftXipVersion | Unset):
        body (CreateDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DraftCreated | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDraft,
    idempotency_key: str,
    xip_version: CreateDraftXipVersion | Unset = UNSET,
) -> DraftCreated | Error | None:
    """Create a draft

     Reads each document from its url once and keeps it: an https link on a public host, answering 200
    with a PDF of at most 25 MiB whose SHA-256 is sha256. XipSign keeps its own copy of the document,
    which the signer is shown and which is sealed: the envelope's documents give that copy's size_bytes
    and sha256. A document is at most 2000 pages. One XipSign does not take answers invalid_request,
    whose details give its place as document and a reason: unreadable, signed, too_many_pages. Send the
    person to prepare_url, which opens the draft in the web app for sender_email, signed in and a member
    of the key's org: the first time before expires_at, and for that person alone after. The envelope
    they send has the draft's id and the key's mode, so getEnvelope and getSealedCopy read it and the
    org's webhooks of that mode are told of it. An org's drafts are limited: past the limit the answer
    is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours with the same
    Idempotency-Key and body is answered with the first response and its X-Request-Id, prepare_url null.

    Args:
        idempotency_key (str):
        xip_version (CreateDraftXipVersion | Unset):
        body (CreateDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DraftCreated | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDraft,
    idempotency_key: str,
    xip_version: CreateDraftXipVersion | Unset = UNSET,
) -> Response[DraftCreated | Error]:
    """Create a draft

     Reads each document from its url once and keeps it: an https link on a public host, answering 200
    with a PDF of at most 25 MiB whose SHA-256 is sha256. XipSign keeps its own copy of the document,
    which the signer is shown and which is sealed: the envelope's documents give that copy's size_bytes
    and sha256. A document is at most 2000 pages. One XipSign does not take answers invalid_request,
    whose details give its place as document and a reason: unreadable, signed, too_many_pages. Send the
    person to prepare_url, which opens the draft in the web app for sender_email, signed in and a member
    of the key's org: the first time before expires_at, and for that person alone after. The envelope
    they send has the draft's id and the key's mode, so getEnvelope and getSealedCopy read it and the
    org's webhooks of that mode are told of it. An org's drafts are limited: past the limit the answer
    is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours with the same
    Idempotency-Key and body is answered with the first response and its X-Request-Id, prepare_url null.

    Args:
        idempotency_key (str):
        xip_version (CreateDraftXipVersion | Unset):
        body (CreateDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DraftCreated | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDraft,
    idempotency_key: str,
    xip_version: CreateDraftXipVersion | Unset = UNSET,
) -> DraftCreated | Error | None:
    """Create a draft

     Reads each document from its url once and keeps it: an https link on a public host, answering 200
    with a PDF of at most 25 MiB whose SHA-256 is sha256. XipSign keeps its own copy of the document,
    which the signer is shown and which is sealed: the envelope's documents give that copy's size_bytes
    and sha256. A document is at most 2000 pages. One XipSign does not take answers invalid_request,
    whose details give its place as document and a reason: unreadable, signed, too_many_pages. Send the
    person to prepare_url, which opens the draft in the web app for sender_email, signed in and a member
    of the key's org: the first time before expires_at, and for that person alone after. The envelope
    they send has the draft's id and the key's mode, so getEnvelope and getSealedCopy read it and the
    org's webhooks of that mode are told of it. An org's drafts are limited: past the limit the answer
    is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours with the same
    Idempotency-Key and body is answered with the first response and its X-Request-Id, prepare_url null.

    Args:
        idempotency_key (str):
        xip_version (CreateDraftXipVersion | Unset):
        body (CreateDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DraftCreated | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            xip_version=xip_version,
        )
    ).parsed
