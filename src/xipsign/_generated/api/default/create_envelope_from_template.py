from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_envelope_from_template import CreateEnvelopeFromTemplate
from ...models.create_envelope_from_template_xip_version import (
    CreateEnvelopeFromTemplateXipVersion,
)
from ...models.envelope_created import EnvelopeCreated
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: CreateEnvelopeFromTemplate,
    idempotency_key: str,
    xip_version: CreateEnvelopeFromTemplateXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/templates/{id}/envelopes".format(
            id=quote(str(id), safe=""),
        ),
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvelopeFromTemplate,
    idempotency_key: str,
    xip_version: CreateEnvelopeFromTemplateXipVersion | Unset = UNSET,
) -> Response[EnvelopeCreated | Error]:
    """Create an envelope from a template

     Creates an envelope from a template of the key's org, with the template's document, fields and
    signing order. recipients holds one person for each of the template's roles, in the template's
    order, and each signs, approves or gets a copy as the role in their place does. A role that signs in
    person takes its host's address in host_email, and no other role takes one. Any other template
    answers not_found. An org's envelopes are limited, and so are those to one recipient's address: past
    a limit the answer is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours
    with the same Idempotency-Key and body is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateEnvelopeFromTemplateXipVersion | Unset):
        body (CreateEnvelopeFromTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeCreated | Error]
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
    body: CreateEnvelopeFromTemplate,
    idempotency_key: str,
    xip_version: CreateEnvelopeFromTemplateXipVersion | Unset = UNSET,
) -> EnvelopeCreated | Error | None:
    """Create an envelope from a template

     Creates an envelope from a template of the key's org, with the template's document, fields and
    signing order. recipients holds one person for each of the template's roles, in the template's
    order, and each signs, approves or gets a copy as the role in their place does. A role that signs in
    person takes its host's address in host_email, and no other role takes one. Any other template
    answers not_found. An org's envelopes are limited, and so are those to one recipient's address: past
    a limit the answer is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours
    with the same Idempotency-Key and body is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateEnvelopeFromTemplateXipVersion | Unset):
        body (CreateEnvelopeFromTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeCreated | Error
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
    body: CreateEnvelopeFromTemplate,
    idempotency_key: str,
    xip_version: CreateEnvelopeFromTemplateXipVersion | Unset = UNSET,
) -> Response[EnvelopeCreated | Error]:
    """Create an envelope from a template

     Creates an envelope from a template of the key's org, with the template's document, fields and
    signing order. recipients holds one person for each of the template's roles, in the template's
    order, and each signs, approves or gets a copy as the role in their place does. A role that signs in
    person takes its host's address in host_email, and no other role takes one. Any other template
    answers not_found. An org's envelopes are limited, and so are those to one recipient's address: past
    a limit the answer is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours
    with the same Idempotency-Key and body is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateEnvelopeFromTemplateXipVersion | Unset):
        body (CreateEnvelopeFromTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopeCreated | Error]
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
    body: CreateEnvelopeFromTemplate,
    idempotency_key: str,
    xip_version: CreateEnvelopeFromTemplateXipVersion | Unset = UNSET,
) -> EnvelopeCreated | Error | None:
    """Create an envelope from a template

     Creates an envelope from a template of the key's org, with the template's document, fields and
    signing order. recipients holds one person for each of the template's roles, in the template's
    order, and each signs, approves or gets a copy as the role in their place does. A role that signs in
    person takes its host's address in host_email, and no other role takes one. Any other template
    answers not_found. An org's envelopes are limited, and so are those to one recipient's address: past
    a limit the answer is rate_limit_exceeded, with Retry-After. A request sent again within 24 hours
    with the same Idempotency-Key and body is answered with the first response and its X-Request-Id.

    Args:
        id (str):
        idempotency_key (str):
        xip_version (CreateEnvelopeFromTemplateXipVersion | Unset):
        body (CreateEnvelopeFromTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopeCreated | Error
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
