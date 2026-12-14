from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envelope_page import EnvelopePage
from ...models.error import Error
from ...models.list_envelopes_state import ListEnvelopesState
from ...models.list_envelopes_xip_version import ListEnvelopesXipVersion
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    state: ListEnvelopesState | Unset = UNSET,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListEnvelopesXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state

    params["starting_after"] = starting_after

    params["ending_before"] = ending_before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/envelopes",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvelopePage | Error | None:
    if response.status_code == 200:
        response_200 = EnvelopePage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[EnvelopePage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: ListEnvelopesState | Unset = UNSET,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListEnvelopesXipVersion | Unset = UNSET,
) -> Response[EnvelopePage | Error]:
    """List envelopes

     Lists the envelopes of the key's org and environment. Newest first, 20 a page where limit is not
    sent. starting_after takes a page's next_cursor and ending_before its previous_cursor, with the same
    state and search.

    Args:
        state (ListEnvelopesState | Unset):
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListEnvelopesXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopePage | Error]
    """

    kwargs = _get_kwargs(
        state=state,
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
    client: AuthenticatedClient | Client,
    state: ListEnvelopesState | Unset = UNSET,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListEnvelopesXipVersion | Unset = UNSET,
) -> EnvelopePage | Error | None:
    """List envelopes

     Lists the envelopes of the key's org and environment. Newest first, 20 a page where limit is not
    sent. starting_after takes a page's next_cursor and ending_before its previous_cursor, with the same
    state and search.

    Args:
        state (ListEnvelopesState | Unset):
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListEnvelopesXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopePage | Error
    """

    return sync_detailed(
        client=client,
        state=state,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: ListEnvelopesState | Unset = UNSET,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListEnvelopesXipVersion | Unset = UNSET,
) -> Response[EnvelopePage | Error]:
    """List envelopes

     Lists the envelopes of the key's org and environment. Newest first, 20 a page where limit is not
    sent. starting_after takes a page's next_cursor and ending_before its previous_cursor, with the same
    state and search.

    Args:
        state (ListEnvelopesState | Unset):
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListEnvelopesXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvelopePage | Error]
    """

    kwargs = _get_kwargs(
        state=state,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    state: ListEnvelopesState | Unset = UNSET,
    starting_after: str | Unset = UNSET,
    ending_before: str | Unset = UNSET,
    limit: int | Unset = 20,
    xip_version: ListEnvelopesXipVersion | Unset = UNSET,
) -> EnvelopePage | Error | None:
    """List envelopes

     Lists the envelopes of the key's org and environment. Newest first, 20 a page where limit is not
    sent. starting_after takes a page's next_cursor and ending_before its previous_cursor, with the same
    state and search.

    Args:
        state (ListEnvelopesState | Unset):
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
        xip_version (ListEnvelopesXipVersion | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvelopePage | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            state=state,
            starting_after=starting_after,
            ending_before=ending_before,
            limit=limit,
            xip_version=xip_version,
        )
    ).parsed
