"""
XipSign's API: one method for each operation its document names, each named by its operation id
in snake case. Each request carries your key, or a connected app's access token, and the version
of the API this SDK was generated from, `API_VERSION`. A method answers the generated `Response`:
its `status_code`, its `content`, its `headers` and `parsed`, which is the answer where the call
went through, `None` where that answer has no body, and the API's `Error` where it didn't. An
answer that isn't the API's raises `UnreadableAnswerError`.
"""

import ipaddress
import json
import re
from collections.abc import Callable
from typing import Any, NoReturn, Self, TypeGuard, TypeVar

import httpx2

from ._document import API_VERSION, BASE_URL
from ._generated.api.default import (
    convert_document,
    create_draft,
    create_envelope,
    create_envelope_from_template,
    create_signing_session,
    create_webhook,
    delete_webhook,
    get_connection,
    get_envelope,
    get_sealed_copy,
    get_signing_request,
    list_envelopes,
    list_signing_requests,
    search_envelopes,
    sign_signing_request,
    void_envelope,
)
from ._generated.client import AuthenticatedClient
from ._generated.models import (
    Connection,
    ConvertDocument,
    ConvertedDocument,
    CreateDraft,
    CreateEnvelope,
    CreateEnvelopeFromTemplate,
    CreateSigningSession,
    CreateWebhook,
    DraftCreated,
    Envelope,
    EnvelopeCreated,
    EnvelopePage,
    EnvelopeVoided,
    Error,
    ListEnvelopesState,
    SealedCopyDownload,
    SearchEnvelopes,
    Signed,
    SigningRequest,
    SigningRequestPage,
    SigningSession,
    SignSigningRequest,
    WebhookCreated,
)
from ._generated.types import UNSET, Response, Unset
from .config import REQUEST_TIMEOUT_SECONDS
from .messages import ANSWER_UNREADABLE, API_KEY_MISSING, BASE_URL_NOT_HTTPS

_HEADER_TEXT = re.compile(r"[\x20-\x7e]+")

_LOOPBACK_IPV6 = ipaddress.IPv6Address("::1")

_UNREAD = (ValueError, TypeError, LookupError, AttributeError, RecursionError)
"""What reading an answer raises where it isn't the API's, from `json` or the generated client."""

T = TypeVar("T")


class UnreadableAnswerError(Exception):
    """
    What a method raises where the answer isn't the API's, such as a gateway's page or an empty
    body: one message, with the answer's status, headers and body.
    """

    status_code: int
    """The answer's HTTP status."""

    headers: httpx2.Headers
    """The answer's headers."""

    content: bytes
    """The answer's body, as it came."""

    def __init__(self, status_code: int, headers: httpx2.Headers, content: bytes) -> None:
        super().__init__(ANSWER_UNREADABLE)
        self.status_code = status_code
        self.headers = headers
        self.content = content


class _RedactedClient(AuthenticatedClient):
    """The generated client, which shows no key where it is printed."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={self._base_url!r})"


def _sendable(api_key: object) -> TypeGuard[str]:
    """Whether `api_key` is a key a request can carry: text, and text a header can hold."""
    return (
        isinstance(api_key, str)
        and api_key.strip() != ""
        and _HEADER_TEXT.fullmatch(api_key) is not None
    )


def _on_this_machine(host: str) -> bool:
    """Whether `host` is this machine: `localhost`, an address in 127.0.0.0/8, or `::1`."""
    if host == "localhost":
        return True
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        return False
    return address == _LOOPBACK_IPV6 or (address.version == 4 and address.is_loopback)


def _scheme_of(base_url: object) -> str:
    """
    The scheme of `base_url`, where a key may be sent to it: https, or http on this machine, read
    by the parser that sends each request. Anything else is refused with the one message.
    """
    if isinstance(base_url, str):
        try:
            url = httpx2.URL(base_url)
        except httpx2.InvalidURL:
            pass
        else:
            if url.host and (
                url.scheme == "https" or (url.scheme == "http" and _on_this_machine(url.host))
            ):
                return url.scheme
    raise ValueError(BASE_URL_NOT_HTTPS)


def _client_of(
    api_key: object,
    base_url: str,
    timeout: float | httpx2.Timeout | None,
    transport: httpx2.BaseTransport | httpx2.AsyncBaseTransport | None,
) -> _RedactedClient:
    """The generated client for `api_key`, or the one message that says what is missing."""
    if not _sendable(api_key):
        # What the runtime says about a key it can't send quotes it, so it goes no further.
        raise TypeError(API_KEY_MISSING)
    httpx_args: dict[str, Any] = {} if transport is None else {"transport": transport}
    if _scheme_of(base_url) == "http":
        # Over http, a proxy would read the key in the clear, so none is taken from the
        # environment or the system, as httpx2 takes them where trust_env is on.
        httpx_args["trust_env"] = False
    return _RedactedClient(
        base_url=base_url,
        token=api_key,
        headers={"Xip-Version": API_VERSION},
        timeout=None if timeout is None else httpx2.Timeout(timeout),
        httpx_args=httpx_args,
    )


def _not_json(constant: str) -> NoReturn:
    """Refuses `NaN`, `Infinity` and `-Infinity`, which `json` reads and JSON doesn't hold."""
    raise ValueError


def _answer(
    build: Callable[..., Response[T]], client: AuthenticatedClient, response: httpx2.Response
) -> Response[T]:
    """
    `response` as the generated `build` reads it, where it is the API's: one JSON value, of the
    shape the document gives its status, each member of its JSON type. Anything else, such as a
    gateway's page, an empty body or JSON of another shape, raises `UnreadableAnswerError`.
    """
    answered: Response[T] | None
    try:
        json.loads(response.content, parse_constant=_not_json)
        answered = build(client=client, response=response)
    except _UNREAD:
        answered = None
    if answered is None or answered.parsed is None:
        raise UnreadableAnswerError(response.status_code, response.headers, response.content)
    return answered


def _removal(
    build: Callable[..., Response[T]], client: AuthenticatedClient, response: httpx2.Response
) -> Response[T]:
    """
    `response` to a removal: a 204, whose status is its whole answer, or else read as any answer
    is, so that the API's refusal is its `Error`.
    """
    if response.status_code == 204:
        return build(client=client, response=response)
    return _answer(build, client, response)


class XipSign:
    """
    XipSign's API: each method answers once the API has.

    ```python
    xipsign = XipSign(api_key=os.environ["XIPSIGN_KEY"])
    response = xipsign.get_envelope(id)
    ```
    """

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = BASE_URL,
        timeout: float | httpx2.Timeout | None = REQUEST_TIMEOUT_SECONDS,
        transport: httpx2.BaseTransport | None = None,
    ) -> None:
        """
        `api_key` is your API key, made in the developer console, or the access token of an app a
        person connected to their organization, which the calls for connected apps take: keep
        either on your server.
        `base_url` is where the API answers: `https://api.xipsign.com` unless you name another.
        Your key is sent to that address alone, over https, or over http on localhost.
        `timeout` is how long a request may wait, in seconds, at each step: the default in
        `xipsign.config` unless you name another, or `None` for no limit.
        `transport` is what each request is sent through: `httpx2`'s own unless you give one.
        """
        self._base_url = base_url
        self._client = _client_of(api_key, base_url, timeout, transport)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={self._base_url!r})"

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exception: object) -> None:
        self.close()

    def close(self) -> None:
        """Closes the connections the client holds."""
        self._client.get_httpx_client().close()

    def _call(self, build: Callable[..., Response[T]], request: dict[str, Any]) -> Response[T]:
        """Sends `request` and reads its answer by the generated `build`."""
        return _answer(build, self._client, self._client.get_httpx_client().request(**request))

    def create_envelope(
        self, *, idempotency_key: str, body: CreateEnvelope
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope."""
        return self._call(
            create_envelope._build_response,
            create_envelope._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    def list_envelopes(
        self,
        *,
        state: ListEnvelopesState | Unset = UNSET,
        starting_after: str | Unset = UNSET,
        ending_before: str | Unset = UNSET,
        limit: int | Unset = 20,
    ) -> Response[EnvelopePage | Error]:
        """List envelopes."""
        return self._call(
            list_envelopes._build_response,
            list_envelopes._get_kwargs(
                state=state, starting_after=starting_after, ending_before=ending_before, limit=limit
            ),
        )

    def search_envelopes(self, *, body: SearchEnvelopes) -> Response[EnvelopePage | Error]:
        """Search envelopes."""
        return self._call(search_envelopes._build_response, search_envelopes._get_kwargs(body=body))

    def get_envelope(self, id: str) -> Response[Envelope | Error]:
        """Retrieve an envelope."""
        return self._call(get_envelope._build_response, get_envelope._get_kwargs(id))

    def get_sealed_copy(self, id: str) -> Response[SealedCopyDownload | Error]:
        """Retrieve an envelope's sealed copy."""
        return self._call(get_sealed_copy._build_response, get_sealed_copy._get_kwargs(id))

    def void_envelope(self, id: str, *, idempotency_key: str) -> Response[EnvelopeVoided | Error]:
        """Void an envelope."""
        return self._call(
            void_envelope._build_response,
            void_envelope._get_kwargs(id, idempotency_key=idempotency_key),
        )

    def convert_document(self, *, body: ConvertDocument) -> Response[ConvertedDocument | Error]:
        """Convert a document to a PDF."""
        return self._call(convert_document._build_response, convert_document._get_kwargs(body=body))

    def create_signing_session(
        self, id: str, *, idempotency_key: str, body: CreateSigningSession
    ) -> Response[SigningSession | Error]:
        """Create a signing session."""
        return self._call(
            create_signing_session._build_response,
            create_signing_session._get_kwargs(id, idempotency_key=idempotency_key, body=body),
        )

    def create_envelope_from_template(
        self, id: str, *, idempotency_key: str, body: CreateEnvelopeFromTemplate
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope from a template."""
        return self._call(
            create_envelope_from_template._build_response,
            create_envelope_from_template._get_kwargs(
                id, idempotency_key=idempotency_key, body=body
            ),
        )

    def create_draft(
        self, *, idempotency_key: str, body: CreateDraft
    ) -> Response[DraftCreated | Error]:
        """Create a draft."""
        return self._call(
            create_draft._build_response,
            create_draft._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    def get_connection(self) -> Response[Connection | Error]:
        """Retrieve the connection, with a connected app's access token."""
        return self._call(get_connection._build_response, get_connection._get_kwargs())

    def list_signing_requests(
        self,
        *,
        starting_after: str | Unset = UNSET,
        ending_before: str | Unset = UNSET,
        limit: int | Unset = 20,
    ) -> Response[SigningRequestPage | Error]:
        """List the envelopes waiting on the person, with a connected app's access token."""
        return self._call(
            list_signing_requests._build_response,
            list_signing_requests._get_kwargs(
                starting_after=starting_after, ending_before=ending_before, limit=limit
            ),
        )

    def get_signing_request(self, id: str) -> Response[SigningRequest | Error]:
        """Retrieve an envelope waiting on the person, with a connected app's access token."""
        return self._call(get_signing_request._build_response, get_signing_request._get_kwargs(id))

    def sign_signing_request(
        self, id: str, *, idempotency_key: str, body: SignSigningRequest
    ) -> Response[Signed | Error]:
        """Sign the envelope as the person, with a connected app's access token."""
        return self._call(
            sign_signing_request._build_response,
            sign_signing_request._get_kwargs(id, idempotency_key=idempotency_key, body=body),
        )

    def create_webhook(
        self, *, idempotency_key: str, body: CreateWebhook
    ) -> Response[WebhookCreated | Error]:
        """Add a webhook, with a connected app's access token."""
        return self._call(
            create_webhook._build_response,
            create_webhook._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    def delete_webhook(self, id: str) -> Response[Any | Error]:
        """Remove a webhook, with the access token of the app that added it."""
        response = self._client.get_httpx_client().request(**delete_webhook._get_kwargs(id))
        return _removal(delete_webhook._build_response, self._client, response)


class AsyncXipSign:
    """
    XipSign's API for `asyncio`: the methods of `XipSign`, each awaited.

    ```python
    async with AsyncXipSign(api_key=os.environ["XIPSIGN_KEY"]) as xipsign:
        response = await xipsign.get_envelope(id)
    ```
    """

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = BASE_URL,
        timeout: float | httpx2.Timeout | None = REQUEST_TIMEOUT_SECONDS,
        transport: httpx2.AsyncBaseTransport | None = None,
    ) -> None:
        """
        `api_key` is your API key, made in the developer console, or the access token of an app a
        person connected to their organization, which the calls for connected apps take: keep
        either on your server.
        `base_url` is where the API answers: `https://api.xipsign.com` unless you name another.
        Your key is sent to that address alone, over https, or over http on localhost.
        `timeout` is how long a request may wait, in seconds, at each step: the default in
        `xipsign.config` unless you name another, or `None` for no limit.
        `transport` is what each request is sent through: `httpx2`'s own unless you give one.
        """
        self._base_url = base_url
        self._client = _client_of(api_key, base_url, timeout, transport)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={self._base_url!r})"

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *exception: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        """Closes the connections the client holds."""
        await self._client.get_async_httpx_client().aclose()

    async def _call(
        self, build: Callable[..., Response[T]], request: dict[str, Any]
    ) -> Response[T]:
        """Sends `request` and reads its answer by the generated `build`."""
        response = await self._client.get_async_httpx_client().request(**request)
        return _answer(build, self._client, response)

    async def create_envelope(
        self, *, idempotency_key: str, body: CreateEnvelope
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope."""
        return await self._call(
            create_envelope._build_response,
            create_envelope._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    async def list_envelopes(
        self,
        *,
        state: ListEnvelopesState | Unset = UNSET,
        starting_after: str | Unset = UNSET,
        ending_before: str | Unset = UNSET,
        limit: int | Unset = 20,
    ) -> Response[EnvelopePage | Error]:
        """List envelopes."""
        return await self._call(
            list_envelopes._build_response,
            list_envelopes._get_kwargs(
                state=state, starting_after=starting_after, ending_before=ending_before, limit=limit
            ),
        )

    async def search_envelopes(self, *, body: SearchEnvelopes) -> Response[EnvelopePage | Error]:
        """Search envelopes."""
        return await self._call(
            search_envelopes._build_response, search_envelopes._get_kwargs(body=body)
        )

    async def get_envelope(self, id: str) -> Response[Envelope | Error]:
        """Retrieve an envelope."""
        return await self._call(get_envelope._build_response, get_envelope._get_kwargs(id))

    async def get_sealed_copy(self, id: str) -> Response[SealedCopyDownload | Error]:
        """Retrieve an envelope's sealed copy."""
        return await self._call(get_sealed_copy._build_response, get_sealed_copy._get_kwargs(id))

    async def void_envelope(
        self, id: str, *, idempotency_key: str
    ) -> Response[EnvelopeVoided | Error]:
        """Void an envelope."""
        return await self._call(
            void_envelope._build_response,
            void_envelope._get_kwargs(id, idempotency_key=idempotency_key),
        )

    async def convert_document(
        self, *, body: ConvertDocument
    ) -> Response[ConvertedDocument | Error]:
        """Convert a document to a PDF."""
        return await self._call(
            convert_document._build_response, convert_document._get_kwargs(body=body)
        )

    async def create_signing_session(
        self, id: str, *, idempotency_key: str, body: CreateSigningSession
    ) -> Response[SigningSession | Error]:
        """Create a signing session."""
        return await self._call(
            create_signing_session._build_response,
            create_signing_session._get_kwargs(id, idempotency_key=idempotency_key, body=body),
        )

    async def create_envelope_from_template(
        self, id: str, *, idempotency_key: str, body: CreateEnvelopeFromTemplate
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope from a template."""
        return await self._call(
            create_envelope_from_template._build_response,
            create_envelope_from_template._get_kwargs(
                id, idempotency_key=idempotency_key, body=body
            ),
        )

    async def create_draft(
        self, *, idempotency_key: str, body: CreateDraft
    ) -> Response[DraftCreated | Error]:
        """Create a draft."""
        return await self._call(
            create_draft._build_response,
            create_draft._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    async def get_connection(self) -> Response[Connection | Error]:
        """Retrieve the connection, with a connected app's access token."""
        return await self._call(get_connection._build_response, get_connection._get_kwargs())

    async def list_signing_requests(
        self,
        *,
        starting_after: str | Unset = UNSET,
        ending_before: str | Unset = UNSET,
        limit: int | Unset = 20,
    ) -> Response[SigningRequestPage | Error]:
        """List the envelopes waiting on the person, with a connected app's access token."""
        return await self._call(
            list_signing_requests._build_response,
            list_signing_requests._get_kwargs(
                starting_after=starting_after, ending_before=ending_before, limit=limit
            ),
        )

    async def get_signing_request(self, id: str) -> Response[SigningRequest | Error]:
        """Retrieve an envelope waiting on the person, with a connected app's access token."""
        return await self._call(
            get_signing_request._build_response, get_signing_request._get_kwargs(id)
        )

    async def sign_signing_request(
        self, id: str, *, idempotency_key: str, body: SignSigningRequest
    ) -> Response[Signed | Error]:
        """Sign the envelope as the person, with a connected app's access token."""
        return await self._call(
            sign_signing_request._build_response,
            sign_signing_request._get_kwargs(id, idempotency_key=idempotency_key, body=body),
        )

    async def create_webhook(
        self, *, idempotency_key: str, body: CreateWebhook
    ) -> Response[WebhookCreated | Error]:
        """Add a webhook, with a connected app's access token."""
        return await self._call(
            create_webhook._build_response,
            create_webhook._get_kwargs(idempotency_key=idempotency_key, body=body),
        )

    async def delete_webhook(self, id: str) -> Response[Any | Error]:
        """Remove a webhook, with the access token of the app that added it."""
        response = await self._client.get_async_httpx_client().request(
            **delete_webhook._get_kwargs(id)
        )
        return _removal(delete_webhook._build_response, self._client, response)
