from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sign_signing_request import SignSigningRequest
from ...models.sign_signing_request_xip_version import SignSigningRequestXipVersion
from ...models.signed import Signed
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: SignSigningRequest,
    idempotency_key: str,
    xip_version: SignSigningRequestXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signing-requests/{id}/sign".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Signed | None:
    if response.status_code == 200:
        response_200 = Signed.from_dict(response.json())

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
) -> Response[Error | Signed]:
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
    body: SignSigningRequest,
    idempotency_key: str,
    xip_version: SignSigningRequestXipVersion | Unset = UNSET,
) -> Response[Error | Signed]:
    """Sign the envelope as the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Signs the person's turn on one: XipSign types the name the sender
    gave the recipient as the signature, and as the initials where the envelope has an initials field,
    so no mark is sent. Exactly one of instruction and reference is required: the text of what the
    person told the app, or the app's own reference to it, which the record keeps with the app and the
    limit. An envelope that is not the person's to sign now answers not_found, a name the typed
    signature cannot draw answers mark_invalid, a field the person must fill and the request leaves
    empty answers field_value_required, and an entry that does not fit its field answers
    field_entry_invalid, each recording nothing. A field the sender tied to a checkbox of the person's
    with shown_when, whose field_id is the checkbox's field ID, shows only while that checkbox is
    checked where checked is true, or is not checked where checked is false: a field that does not show
    needs no value, and an entry for one answers field_entry_invalid. A field of kind attachment takes
    its file on XipSign's page alone, so a turn where one shows is signed there: the request answers
    field_value_required, recording nothing. A request sent again within 24 hours with the same
    Idempotency-Key is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (SignSigningRequestXipVersion | Unset):
        body (SignSigningRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Signed]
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
    client: AuthenticatedClient,
    body: SignSigningRequest,
    idempotency_key: str,
    xip_version: SignSigningRequestXipVersion | Unset = UNSET,
) -> Error | Signed | None:
    """Sign the envelope as the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Signs the person's turn on one: XipSign types the name the sender
    gave the recipient as the signature, and as the initials where the envelope has an initials field,
    so no mark is sent. Exactly one of instruction and reference is required: the text of what the
    person told the app, or the app's own reference to it, which the record keeps with the app and the
    limit. An envelope that is not the person's to sign now answers not_found, a name the typed
    signature cannot draw answers mark_invalid, a field the person must fill and the request leaves
    empty answers field_value_required, and an entry that does not fit its field answers
    field_entry_invalid, each recording nothing. A field the sender tied to a checkbox of the person's
    with shown_when, whose field_id is the checkbox's field ID, shows only while that checkbox is
    checked where checked is true, or is not checked where checked is false: a field that does not show
    needs no value, and an entry for one answers field_entry_invalid. A field of kind attachment takes
    its file on XipSign's page alone, so a turn where one shows is signed there: the request answers
    field_value_required, recording nothing. A request sent again within 24 hours with the same
    Idempotency-Key is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (SignSigningRequestXipVersion | Unset):
        body (SignSigningRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Signed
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
    client: AuthenticatedClient,
    body: SignSigningRequest,
    idempotency_key: str,
    xip_version: SignSigningRequestXipVersion | Unset = UNSET,
) -> Response[Error | Signed]:
    """Sign the envelope as the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Signs the person's turn on one: XipSign types the name the sender
    gave the recipient as the signature, and as the initials where the envelope has an initials field,
    so no mark is sent. Exactly one of instruction and reference is required: the text of what the
    person told the app, or the app's own reference to it, which the record keeps with the app and the
    limit. An envelope that is not the person's to sign now answers not_found, a name the typed
    signature cannot draw answers mark_invalid, a field the person must fill and the request leaves
    empty answers field_value_required, and an entry that does not fit its field answers
    field_entry_invalid, each recording nothing. A field the sender tied to a checkbox of the person's
    with shown_when, whose field_id is the checkbox's field ID, shows only while that checkbox is
    checked where checked is true, or is not checked where checked is false: a field that does not show
    needs no value, and an entry for one answers field_entry_invalid. A field of kind attachment takes
    its file on XipSign's page alone, so a turn where one shows is signed there: the request answers
    field_value_required, recording nothing. A request sent again within 24 hours with the same
    Idempotency-Key is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (SignSigningRequestXipVersion | Unset):
        body (SignSigningRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Signed]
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
    client: AuthenticatedClient,
    body: SignSigningRequest,
    idempotency_key: str,
    xip_version: SignSigningRequestXipVersion | Unset = UNSET,
) -> Error | Signed | None:
    """Sign the envelope as the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them. Signs the person's turn on one: XipSign types the name the sender
    gave the recipient as the signature, and as the initials where the envelope has an initials field,
    so no mark is sent. Exactly one of instruction and reference is required: the text of what the
    person told the app, or the app's own reference to it, which the record keeps with the app and the
    limit. An envelope that is not the person's to sign now answers not_found, a name the typed
    signature cannot draw answers mark_invalid, a field the person must fill and the request leaves
    empty answers field_value_required, and an entry that does not fit its field answers
    field_entry_invalid, each recording nothing. A field the sender tied to a checkbox of the person's
    with shown_when, whose field_id is the checkbox's field ID, shows only while that checkbox is
    checked where checked is true, or is not checked where checked is false: a field that does not show
    needs no value, and an entry for one answers field_entry_invalid. A field of kind attachment takes
    its file on XipSign's page alone, so a turn where one shows is signed there: the request answers
    field_value_required, recording nothing. A request sent again within 24 hours with the same
    Idempotency-Key is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (SignSigningRequestXipVersion | Unset):
        body (SignSigningRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Signed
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
