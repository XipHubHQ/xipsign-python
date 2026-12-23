from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_signing_requests_xip_version import ListSigningRequestsXipVersion
from ...models.signing_request_page import SigningRequestPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListSigningRequestsXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    params: dict[str, Any] = {}

    params["starting_after"] = starting_after

    params["ending_before"] = ending_before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/signing-requests",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SigningRequestPage | None:
    if response.status_code == 200:
        response_200 = SigningRequestPage.from_dict(response.json())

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
) -> Response[Error | SigningRequestPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListSigningRequestsXipVersion | Unset = UNSET,
) -> Response[Error | SigningRequestPage]:
    """List the envelopes waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them.

    Args:
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListSigningRequestsXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningRequestPage]
    """

    kwargs = _get_kwargs(
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
        xip_version=xip_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListSigningRequestsXipVersion | Unset = UNSET,
) -> Error | SigningRequestPage | None:
    """List the envelopes waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them.

    Args:
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListSigningRequestsXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningRequestPage
    """

    return sync_detailed(
        client=client,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListSigningRequestsXipVersion | Unset = UNSET,
) -> Response[Error | SigningRequestPage]:
    """List the envelopes waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them.

    Args:
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListSigningRequestsXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningRequestPage]
    """

    kwargs = _get_kwargs(
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListSigningRequestsXipVersion | Unset = UNSET,
) -> Error | SigningRequestPage | None:
    """List the envelopes waiting on the person

     Takes the access token of an app a person connected, never an API key, and answers only while the
    app holds a signing limit the person approved: without one, 403 signing_limit_required. The
    envelopes are those sent to the address the person proved when they approved the limit, from any
    sender, that are open and wait on the person's signature now. An envelope whose org asks for an
    emailed code is not among them.

    Args:
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListSigningRequestsXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningRequestPage
    """

    return (
        await asyncio_detailed(
            client=client,
            starting_after=starting_after,
            ending_before=ending_before,
            limit=limit,
            xip_version=xip_version,
        )
    ).parsed
