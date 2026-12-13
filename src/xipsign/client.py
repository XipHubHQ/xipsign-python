"""
XipSign's API: one method for each operation its document names, each named by its operation id
in snake case. Each request carries your key and the version of the API this SDK was generated
from, `API_VERSION`. A method answers the generated `Response`: its `status_code`, its `content`,
its `headers` and `parsed`, which is the answer where the call went through and the API's `Error`
where it didn't.
"""

import re
from typing import Self, TypeGuard

import httpx2

from ._document import API_VERSION, BASE_URL
from ._generated.api.default import (
    convert_document,
    create_draft,
    create_envelope,
    create_envelope_from_template,
    create_signing_session,
    get_envelope,
    get_sealed_copy,
    void_envelope,
)
from ._generated.client import AuthenticatedClient
from ._generated.models import (
    ConvertDocument,
    ConvertedDocument,
    CreateDraft,
    CreateEnvelope,
    CreateEnvelopeFromTemplate,
    CreateSigningSession,
    DraftCreated,
    Envelope,
    EnvelopeCreated,
    EnvelopeVoided,
    Error,
    SealedCopyDownload,
    SigningSession,
)
from ._generated.types import Response
from .config import REQUEST_TIMEOUT_SECONDS
from .messages import API_KEY_MISSING

_HEADER_TEXT = re.compile(r"[\x20-\x7e]+")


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


def _client_of(
    api_key: object,
    base_url: str,
    timeout: float | httpx2.Timeout | None,
    transport: httpx2.BaseTransport | httpx2.AsyncBaseTransport | None,
) -> _RedactedClient:
    """The generated client for `api_key`, or the one message that says a key is needed."""
    if not _sendable(api_key):
        # What the runtime says about a key it can't send quotes it, so it goes no further.
        raise TypeError(API_KEY_MISSING)
    return _RedactedClient(
        base_url=base_url,
        token=api_key,
        headers={"Xip-Version": API_VERSION},
        timeout=None if timeout is None else httpx2.Timeout(timeout),
        httpx_args={} if transport is None else {"transport": transport},
    )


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
        `api_key` is your API key, made in the developer console: keep it on your server.
        `base_url` is where the API answers: `https://api.xipsign.com` unless you name another.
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

    def create_envelope(
        self, *, idempotency_key: str, body: CreateEnvelope
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope."""
        return create_envelope.sync_detailed(
            client=self._client, idempotency_key=idempotency_key, body=body
        )

    def get_envelope(self, id: str) -> Response[Envelope | Error]:
        """Retrieve an envelope."""
        return get_envelope.sync_detailed(id, client=self._client)

    def get_sealed_copy(self, id: str) -> Response[SealedCopyDownload | Error]:
        """Retrieve an envelope's sealed copy."""
        return get_sealed_copy.sync_detailed(id, client=self._client)

    def void_envelope(self, id: str, *, idempotency_key: str) -> Response[EnvelopeVoided | Error]:
        """Void an envelope."""
        return void_envelope.sync_detailed(id, client=self._client, idempotency_key=idempotency_key)

    def convert_document(self, *, body: ConvertDocument) -> Response[ConvertedDocument | Error]:
        """Convert a document to a PDF."""
        return convert_document.sync_detailed(client=self._client, body=body)

    def create_signing_session(
        self, id: str, *, idempotency_key: str, body: CreateSigningSession
    ) -> Response[SigningSession | Error]:
        """Create a signing session."""
        return create_signing_session.sync_detailed(
            id, client=self._client, idempotency_key=idempotency_key, body=body
        )

    def create_envelope_from_template(
        self, id: str, *, idempotency_key: str, body: CreateEnvelopeFromTemplate
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope from a template."""
        return create_envelope_from_template.sync_detailed(
            id, client=self._client, idempotency_key=idempotency_key, body=body
        )

    def create_draft(
        self, *, idempotency_key: str, body: CreateDraft
    ) -> Response[DraftCreated | Error]:
        """Create a draft."""
        return create_draft.sync_detailed(
            client=self._client, idempotency_key=idempotency_key, body=body
        )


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
        `api_key` is your API key, made in the developer console: keep it on your server.
        `base_url` is where the API answers: `https://api.xipsign.com` unless you name another.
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

    async def create_envelope(
        self, *, idempotency_key: str, body: CreateEnvelope
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope."""
        return await create_envelope.asyncio_detailed(
            client=self._client, idempotency_key=idempotency_key, body=body
        )

    async def get_envelope(self, id: str) -> Response[Envelope | Error]:
        """Retrieve an envelope."""
        return await get_envelope.asyncio_detailed(id, client=self._client)

    async def get_sealed_copy(self, id: str) -> Response[SealedCopyDownload | Error]:
        """Retrieve an envelope's sealed copy."""
        return await get_sealed_copy.asyncio_detailed(id, client=self._client)

    async def void_envelope(
        self, id: str, *, idempotency_key: str
    ) -> Response[EnvelopeVoided | Error]:
        """Void an envelope."""
        return await void_envelope.asyncio_detailed(
            id, client=self._client, idempotency_key=idempotency_key
        )

    async def convert_document(
        self, *, body: ConvertDocument
    ) -> Response[ConvertedDocument | Error]:
        """Convert a document to a PDF."""
        return await convert_document.asyncio_detailed(client=self._client, body=body)

    async def create_signing_session(
        self, id: str, *, idempotency_key: str, body: CreateSigningSession
    ) -> Response[SigningSession | Error]:
        """Create a signing session."""
        return await create_signing_session.asyncio_detailed(
            id, client=self._client, idempotency_key=idempotency_key, body=body
        )

    async def create_envelope_from_template(
        self, id: str, *, idempotency_key: str, body: CreateEnvelopeFromTemplate
    ) -> Response[EnvelopeCreated | Error]:
        """Create an envelope from a template."""
        return await create_envelope_from_template.asyncio_detailed(
            id, client=self._client, idempotency_key=idempotency_key, body=body
        )

    async def create_draft(
        self, *, idempotency_key: str, body: CreateDraft
    ) -> Response[DraftCreated | Error]:
        """Create a draft."""
        return await create_draft.asyncio_detailed(
            client=self._client, idempotency_key=idempotency_key, body=body
        )
