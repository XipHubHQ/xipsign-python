from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_signing_request_xip_version import GetSigningRequestXipVersion
from ...models.signing_request import SigningRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    xip_version: GetSigningRequestXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/signing-requests/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SigningRequest | None:
    if response.status_code == 200:
        response_200 = SigningRequest.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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
) -> Response[Error | SigningRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    xip_version: GetSigningRequestXipVersion | Unset = UNSET,
) -> Response[Error | SigningRequest]:
    """Retrieve an envelope waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Reads one with its documents and the fields the person fills; any
    other envelope answers not_found. Its filled member holds what the sender and the signers who have
    signed already filled in on the documents, a signature or initials given as the signer's name and a
    hash, and an attached file by its name alone. The linked files do not show these, so show them to
    the person before they sign; the envelope's ledger records them as shown through the app. A field
    the sender tied to a checkbox of the person's with shown_when, whose field_id is the checkbox's
    field ID, shows only while that checkbox is checked where checked is true, or is not checked where
    checked is false: a field that does not show takes no entry. Each document has a link on the files
    host, and reading its bytes through the link is recorded in the envelope's ledger as a view made
    through the app, naming the app and the limit.

    Args:
        id (str):
        xip_version (GetSigningRequestXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningRequest]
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
    client: AuthenticatedClient,
    xip_version: GetSigningRequestXipVersion | Unset = UNSET,
) -> Error | SigningRequest | None:
    """Retrieve an envelope waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Reads one with its documents and the fields the person fills; any
    other envelope answers not_found. Its filled member holds what the sender and the signers who have
    signed already filled in on the documents, a signature or initials given as the signer's name and a
    hash, and an attached file by its name alone. The linked files do not show these, so show them to
    the person before they sign; the envelope's ledger records them as shown through the app. A field
    the sender tied to a checkbox of the person's with shown_when, whose field_id is the checkbox's
    field ID, shows only while that checkbox is checked where checked is true, or is not checked where
    checked is false: a field that does not show takes no entry. Each document has a link on the files
    host, and reading its bytes through the link is recorded in the envelope's ledger as a view made
    through the app, naming the app and the limit.

    Args:
        id (str):
        xip_version (GetSigningRequestXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningRequest
    """

    return sync_detailed(
        id=id,
        client=client,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    xip_version: GetSigningRequestXipVersion | Unset = UNSET,
) -> Response[Error | SigningRequest]:
    """Retrieve an envelope waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Reads one with its documents and the fields the person fills; any
    other envelope answers not_found. Its filled member holds what the sender and the signers who have
    signed already filled in on the documents, a signature or initials given as the signer's name and a
    hash, and an attached file by its name alone. The linked files do not show these, so show them to
    the person before they sign; the envelope's ledger records them as shown through the app. A field
    the sender tied to a checkbox of the person's with shown_when, whose field_id is the checkbox's
    field ID, shows only while that checkbox is checked where checked is true, or is not checked where
    checked is false: a field that does not show takes no entry. Each document has a link on the files
    host, and reading its bytes through the link is recorded in the envelope's ledger as a view made
    through the app, naming the app and the limit.

    Args:
        id (str):
        xip_version (GetSigningRequestXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningRequest]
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
    client: AuthenticatedClient,
    xip_version: GetSigningRequestXipVersion | Unset = UNSET,
) -> Error | SigningRequest | None:
    """Retrieve an envelope waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Reads one with its documents and the fields the person fills; any
    other envelope answers not_found. Its filled member holds what the sender and the signers who have
    signed already filled in on the documents, a signature or initials given as the signer's name and a
    hash, and an attached file by its name alone. The linked files do not show these, so show them to
    the person before they sign; the envelope's ledger records them as shown through the app. A field
    the sender tied to a checkbox of the person's with shown_when, whose field_id is the checkbox's
    field ID, shows only while that checkbox is checked where checked is true, or is not checked where
    checked is false: a field that does not show takes no entry. Each document has a link on the files
    host, and reading its bytes through the link is recorded in the envelope's ledger as a view made
    through the app, naming the app and the limit.

    Args:
        id (str):
        xip_version (GetSigningRequestXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningRequest
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            xip_version=xip_version,
        )
    ).parsed
