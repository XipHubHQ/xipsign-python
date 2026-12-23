from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envelope import Envelope
from ...models.error import Error
from ...models.get_envelope_xip_version import GetEnvelopeXipVersion
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    xip_version: GetEnvelopeXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/envelopes/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Envelope | Error | None:
    if response.status_code == 200:
        response_200 = Envelope.from_dict(response.json())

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
) -> Response[Envelope | Error]:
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
    xip_version: GetEnvelopeXipVersion | Unset = UNSET,
) -> Response[Envelope | Error]:
    """Retrieve an envelope

     Reads an envelope of the key's org and environment. Any other envelope answers not_found. An
    envelope every signer has signed and every approver has approved is signed until its seal is made,
    and completed after; with a signer or an approver still to act it is sent. A recipient's status can
    end handed_off, where a signer or an approver passed their turn to another person: handed_off_to
    names that person, who is a recipient of their own with the same order, so two recipients can share
    one order, and an envelope can hold more recipients than the request that made it named. While it is
    signed, seal_failure holds the code and the time of the last try that did not finish, and is null
    before one fails and once it is completed; XipSign tries again. The codes: credential_unconfigured,
    no signing key is set for the environment of the envelope; signer_unavailable, the signing key did
    not answer; signer_certificate_invalid, the signing certificate cannot be used; timestamp_missing,
    no timestamp was given; timestamp_invalid, a timestamp given did not verify; signature_invalid, the
    signature did not verify; signature_too_large, the signature did not fit in the file;
    document_altered, the sealed file did not begin with the file sealed; document_unreadable, the
    document is not a readable PDF; document_missing, the stored document is missing or is not the one
    recorded; storage_unavailable, the document store did not answer; ledger_unverified, the envelope's
    record did not verify; fields_mismatch, a field's value is not the one the record holds;
    final_document_invalid, the final document cannot be drawn. Once it is completed, sealed_copy holds
    the size, the SHA-256 and the time of its sealed copy, and is null before.

    Args:
        id (str):
        xip_version (GetEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | Error]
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
    xip_version: GetEnvelopeXipVersion | Unset = UNSET,
) -> Envelope | Error | None:
    """Retrieve an envelope

     Reads an envelope of the key's org and environment. Any other envelope answers not_found. An
    envelope every signer has signed and every approver has approved is signed until its seal is made,
    and completed after; with a signer or an approver still to act it is sent. A recipient's status can
    end handed_off, where a signer or an approver passed their turn to another person: handed_off_to
    names that person, who is a recipient of their own with the same order, so two recipients can share
    one order, and an envelope can hold more recipients than the request that made it named. While it is
    signed, seal_failure holds the code and the time of the last try that did not finish, and is null
    before one fails and once it is completed; XipSign tries again. The codes: credential_unconfigured,
    no signing key is set for the environment of the envelope; signer_unavailable, the signing key did
    not answer; signer_certificate_invalid, the signing certificate cannot be used; timestamp_missing,
    no timestamp was given; timestamp_invalid, a timestamp given did not verify; signature_invalid, the
    signature did not verify; signature_too_large, the signature did not fit in the file;
    document_altered, the sealed file did not begin with the file sealed; document_unreadable, the
    document is not a readable PDF; document_missing, the stored document is missing or is not the one
    recorded; storage_unavailable, the document store did not answer; ledger_unverified, the envelope's
    record did not verify; fields_mismatch, a field's value is not the one the record holds;
    final_document_invalid, the final document cannot be drawn. Once it is completed, sealed_copy holds
    the size, the SHA-256 and the time of its sealed copy, and is null before.

    Args:
        id (str):
        xip_version (GetEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | Error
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
    xip_version: GetEnvelopeXipVersion | Unset = UNSET,
) -> Response[Envelope | Error]:
    """Retrieve an envelope

     Reads an envelope of the key's org and environment. Any other envelope answers not_found. An
    envelope every signer has signed and every approver has approved is signed until its seal is made,
    and completed after; with a signer or an approver still to act it is sent. A recipient's status can
    end handed_off, where a signer or an approver passed their turn to another person: handed_off_to
    names that person, who is a recipient of their own with the same order, so two recipients can share
    one order, and an envelope can hold more recipients than the request that made it named. While it is
    signed, seal_failure holds the code and the time of the last try that did not finish, and is null
    before one fails and once it is completed; XipSign tries again. The codes: credential_unconfigured,
    no signing key is set for the environment of the envelope; signer_unavailable, the signing key did
    not answer; signer_certificate_invalid, the signing certificate cannot be used; timestamp_missing,
    no timestamp was given; timestamp_invalid, a timestamp given did not verify; signature_invalid, the
    signature did not verify; signature_too_large, the signature did not fit in the file;
    document_altered, the sealed file did not begin with the file sealed; document_unreadable, the
    document is not a readable PDF; document_missing, the stored document is missing or is not the one
    recorded; storage_unavailable, the document store did not answer; ledger_unverified, the envelope's
    record did not verify; fields_mismatch, a field's value is not the one the record holds;
    final_document_invalid, the final document cannot be drawn. Once it is completed, sealed_copy holds
    the size, the SHA-256 and the time of its sealed copy, and is null before.

    Args:
        id (str):
        xip_version (GetEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | Error]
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
    xip_version: GetEnvelopeXipVersion | Unset = UNSET,
) -> Envelope | Error | None:
    """Retrieve an envelope

     Reads an envelope of the key's org and environment. Any other envelope answers not_found. An
    envelope every signer has signed and every approver has approved is signed until its seal is made,
    and completed after; with a signer or an approver still to act it is sent. A recipient's status can
    end handed_off, where a signer or an approver passed their turn to another person: handed_off_to
    names that person, who is a recipient of their own with the same order, so two recipients can share
    one order, and an envelope can hold more recipients than the request that made it named. While it is
    signed, seal_failure holds the code and the time of the last try that did not finish, and is null
    before one fails and once it is completed; XipSign tries again. The codes: credential_unconfigured,
    no signing key is set for the environment of the envelope; signer_unavailable, the signing key did
    not answer; signer_certificate_invalid, the signing certificate cannot be used; timestamp_missing,
    no timestamp was given; timestamp_invalid, a timestamp given did not verify; signature_invalid, the
    signature did not verify; signature_too_large, the signature did not fit in the file;
    document_altered, the sealed file did not begin with the file sealed; document_unreadable, the
    document is not a readable PDF; document_missing, the stored document is missing or is not the one
    recorded; storage_unavailable, the document store did not answer; ledger_unverified, the envelope's
    record did not verify; fields_mismatch, a field's value is not the one the record holds;
    final_document_invalid, the final document cannot be drawn. Once it is completed, sealed_copy holds
    the size, the SHA-256 and the time of its sealed copy, and is null before.

    Args:
        id (str):
        xip_version (GetEnvelopeXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            xip_version=xip_version,
        )
    ).parsed
