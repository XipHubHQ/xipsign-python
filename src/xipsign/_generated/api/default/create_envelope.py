from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_envelope import CreateEnvelope
from ...models.create_envelope_xip_version import CreateEnvelopeXipVersion
from ...models.envelope_created import EnvelopeCreated
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateEnvelope,
    idempotency_key: str,
    xip_version: CreateEnvelopeXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/envelopes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvelopeCreated | Error | None:
    if response.status_code == 201:
        response_201 = EnvelopeCreated.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 408:
        response_408 = Error.from_dict(response.json())

        return response_408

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
) -> Response[EnvelopeCreated | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvelope,
    idempotency_key: str,
    xip_version: CreateEnvelopeXipVersion | Unset = UNSET,
) -> Response[EnvelopeCreated | Error]:
    """Create an envelope

     The document is at most 25 MiB, which the request holds as base64. XipSign keeps its own copy of the
    document, which the signer is shown and which is sealed: the envelope's documents give that copy's
    size_bytes and sha256. A document is at most 2000 pages. One XipSign does not take answers
    invalid_request, whose details give its place as document and a reason: unreadable, signed,
    too_many_pages. A field with shown_when shows only while the checkbox it names, by its place in
    fields from 1, is checked where checked is true, or is not checked where checked is false: the
    checkbox is another field of the same recipient and has no shown_when of its own. A field that is
    not showing needs no value and is not in the sealed copy. A value given to a field that the sender's
    own checkbox keeps from ever showing answers invalid_request. A field of kind attachment asks its
    signer for one file, a PDF, JPG or PNG of at most 100 pages, in the words of its label where it has
    one, and an envelope holds at most 5 of them. The pages of each attached file follow the documents'
    in the sealed copy, before its certificate of completion. An org's envelopes are limited, and so are
    those to one address, counted for each recipient whose mail reaches it, the recipient's own and the
    host's of a signer in person: past a limit the answer is rate_limit_exceeded, with Retry-After. A
    request sent again within 24 hours with the same Idempotency-Key and body is answered with the first
    response and its X-Request-Id.

    Args:
        idempotency_key (str):
        xip_version (CreateEnvelopeXipVersion | Unset):
        body (CreateEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeCreated | Error]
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
    body: CreateEnvelope,
    idempotency_key: str,
    xip_version: CreateEnvelopeXipVersion | Unset = UNSET,
) -> EnvelopeCreated | Error | None:
    """Create an envelope

     The document is at most 25 MiB, which the request holds as base64. XipSign keeps its own copy of the
    document, which the signer is shown and which is sealed: the envelope's documents give that copy's
    size_bytes and sha256. A document is at most 2000 pages. One XipSign does not take answers
    invalid_request, whose details give its place as document and a reason: unreadable, signed,
    too_many_pages. A field with shown_when shows only while the checkbox it names, by its place in
    fields from 1, is checked where checked is true, or is not checked where checked is false: the
    checkbox is another field of the same recipient and has no shown_when of its own. A field that is
    not showing needs no value and is not in the sealed copy. A value given to a field that the sender's
    own checkbox keeps from ever showing answers invalid_request. A field of kind attachment asks its
    signer for one file, a PDF, JPG or PNG of at most 100 pages, in the words of its label where it has
    one, and an envelope holds at most 5 of them. The pages of each attached file follow the documents'
    in the sealed copy, before its certificate of completion. An org's envelopes are limited, and so are
    those to one address, counted for each recipient whose mail reaches it, the recipient's own and the
    host's of a signer in person: past a limit the answer is rate_limit_exceeded, with Retry-After. A
    request sent again within 24 hours with the same Idempotency-Key and body is answered with the first
    response and its X-Request-Id.

    Args:
        idempotency_key (str):
        xip_version (CreateEnvelopeXipVersion | Unset):
        body (CreateEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeCreated | Error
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
    body: CreateEnvelope,
    idempotency_key: str,
    xip_version: CreateEnvelopeXipVersion | Unset = UNSET,
) -> Response[EnvelopeCreated | Error]:
    """Create an envelope

     The document is at most 25 MiB, which the request holds as base64. XipSign keeps its own copy of the
    document, which the signer is shown and which is sealed: the envelope's documents give that copy's
    size_bytes and sha256. A document is at most 2000 pages. One XipSign does not take answers
    invalid_request, whose details give its place as document and a reason: unreadable, signed,
    too_many_pages. A field with shown_when shows only while the checkbox it names, by its place in
    fields from 1, is checked where checked is true, or is not checked where checked is false: the
    checkbox is another field of the same recipient and has no shown_when of its own. A field that is
    not showing needs no value and is not in the sealed copy. A value given to a field that the sender's
    own checkbox keeps from ever showing answers invalid_request. A field of kind attachment asks its
    signer for one file, a PDF, JPG or PNG of at most 100 pages, in the words of its label where it has
    one, and an envelope holds at most 5 of them. The pages of each attached file follow the documents'
    in the sealed copy, before its certificate of completion. An org's envelopes are limited, and so are
    those to one address, counted for each recipient whose mail reaches it, the recipient's own and the
    host's of a signer in person: past a limit the answer is rate_limit_exceeded, with Retry-After. A
    request sent again within 24 hours with the same Idempotency-Key and body is answered with the first
    response and its X-Request-Id.

    Args:
        idempotency_key (str):
        xip_version (CreateEnvelopeXipVersion | Unset):
        body (CreateEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeCreated | Error]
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
    body: CreateEnvelope,
    idempotency_key: str,
    xip_version: CreateEnvelopeXipVersion | Unset = UNSET,
) -> EnvelopeCreated | Error | None:
    """Create an envelope

     The document is at most 25 MiB, which the request holds as base64. XipSign keeps its own copy of the
    document, which the signer is shown and which is sealed: the envelope's documents give that copy's
    size_bytes and sha256. A document is at most 2000 pages. One XipSign does not take answers
    invalid_request, whose details give its place as document and a reason: unreadable, signed,
    too_many_pages. A field with shown_when shows only while the checkbox it names, by its place in
    fields from 1, is checked where checked is true, or is not checked where checked is false: the
    checkbox is another field of the same recipient and has no shown_when of its own. A field that is
    not showing needs no value and is not in the sealed copy. A value given to a field that the sender's
    own checkbox keeps from ever showing answers invalid_request. A field of kind attachment asks its
    signer for one file, a PDF, JPG or PNG of at most 100 pages, in the words of its label where it has
    one, and an envelope holds at most 5 of them. The pages of each attached file follow the documents'
    in the sealed copy, before its certificate of completion. An org's envelopes are limited, and so are
    those to one address, counted for each recipient whose mail reaches it, the recipient's own and the
    host's of a signer in person: past a limit the answer is rate_limit_exceeded, with Retry-After. A
    request sent again within 24 hours with the same Idempotency-Key and body is answered with the first
    response and its X-Request-Id.

    Args:
        idempotency_key (str):
        xip_version (CreateEnvelopeXipVersion | Unset):
        body (CreateEnvelope):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeCreated | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            xip_version=xip_version,
        )
    ).parsed
