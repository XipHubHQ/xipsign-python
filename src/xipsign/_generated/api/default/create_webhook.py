from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_webhook import CreateWebhook
from ...models.create_webhook_xip_version import CreateWebhookXipVersion
from ...models.error import Error
from ...models.webhook_created import WebhookCreated
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateWebhook,
    idempotency_key: str,
    xip_version: CreateWebhookXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | WebhookCreated | None:
    if response.status_code == 201:
        response_201 = WebhookCreated.from_dict(response.json())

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
) -> Response[Error | WebhookCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWebhook,
    idempotency_key: str,
    xip_version: CreateWebhookXipVersion | Unset = UNSET,
) -> Response[Error | WebhookCreated]:
    """Add a webhook

     Takes the access token of an app a person connected, never an API key. The webhook is sent the
    events it names, of the live envelopes of the organization the app was connected in. A person's app
    holds at most 50 webhooks; past that, 409 conflict. A webhook is removed when the app is
    disconnected or the person leaves the organization, and when its address answers 410. A request sent
    again within 24 hours with the same Idempotency-Key and body is answered with the first response and
    its X-Request-Id, secret null.

    Args:
        idempotency_key (str):
        xip_version (CreateWebhookXipVersion | Unset):
        body (CreateWebhook):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookCreated]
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
    client: AuthenticatedClient,
    body: CreateWebhook,
    idempotency_key: str,
    xip_version: CreateWebhookXipVersion | Unset = UNSET,
) -> Error | WebhookCreated | None:
    """Add a webhook

     Takes the access token of an app a person connected, never an API key. The webhook is sent the
    events it names, of the live envelopes of the organization the app was connected in. A person's app
    holds at most 50 webhooks; past that, 409 conflict. A webhook is removed when the app is
    disconnected or the person leaves the organization, and when its address answers 410. A request sent
    again within 24 hours with the same Idempotency-Key and body is answered with the first response and
    its X-Request-Id, secret null.

    Args:
        idempotency_key (str):
        xip_version (CreateWebhookXipVersion | Unset):
        body (CreateWebhook):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookCreated
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWebhook,
    idempotency_key: str,
    xip_version: CreateWebhookXipVersion | Unset = UNSET,
) -> Response[Error | WebhookCreated]:
    """Add a webhook

     Takes the access token of an app a person connected, never an API key. The webhook is sent the
    events it names, of the live envelopes of the organization the app was connected in. A person's app
    holds at most 50 webhooks; past that, 409 conflict. A webhook is removed when the app is
    disconnected or the person leaves the organization, and when its address answers 410. A request sent
    again within 24 hours with the same Idempotency-Key and body is answered with the first response and
    its X-Request-Id, secret null.

    Args:
        idempotency_key (str):
        xip_version (CreateWebhookXipVersion | Unset):
        body (CreateWebhook):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookCreated]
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
    client: AuthenticatedClient,
    body: CreateWebhook,
    idempotency_key: str,
    xip_version: CreateWebhookXipVersion | Unset = UNSET,
) -> Error | WebhookCreated | None:
    """Add a webhook

     Takes the access token of an app a person connected, never an API key. The webhook is sent the
    events it names, of the live envelopes of the organization the app was connected in. A person's app
    holds at most 50 webhooks; past that, 409 conflict. A webhook is removed when the app is
    disconnected or the person leaves the organization, and when its address answers 410. A request sent
    again within 24 hours with the same Idempotency-Key and body is answered with the first response and
    its X-Request-Id, secret null.

    Args:
        idempotency_key (str):
        xip_version (CreateWebhookXipVersion | Unset):
        body (CreateWebhook):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookCreated
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            xip_version=xip_version,
        )
    ).parsed
