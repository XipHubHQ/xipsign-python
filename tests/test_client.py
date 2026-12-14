"""
`XipSign` and `AsyncXipSign` against the OpenAPI document they are generated from: one method for
each operation, and each request as the document names it, sent through a stand-in transport that
answers with the document's own examples.
"""

import asyncio
import inspect
import json
import re
import traceback
import uuid
from pathlib import Path
from typing import Any, cast

import httpx2
import pytest

from xipsign import API_VERSION, AsyncXipSign, UnreadableAnswerError, XipSign, models
from xipsign._document import BASE_URL
from xipsign.config import REQUEST_TIMEOUT_SECONDS
from xipsign.messages import ANSWER_UNREADABLE, API_KEY_MISSING, BASE_URL_NOT_HTTPS

DOCUMENT = json.loads((Path(__file__).parent.parent / "openapi.json").read_text())

OPERATIONS: dict[str, tuple[str, str, dict[str, Any]]] = {
    operation["operationId"]: (verb, path, operation)
    for path, item in DOCUMENT["paths"].items()
    for verb, operation in item.items()
}
"""Each operation of the document by its operation id: its verb, its path and its object."""

ENVELOPE_ID = "01JF8Q4ZK3M7T2V9W5X1YH0RAB"
IDEMPOTENCY_KEY = str(uuid.uuid4())
KEY_PREFIX = "xipsign_key_test_"
KEY = KEY_PREFIX + "a1" * 16
"""A key as XipSign writes one, made for the spec."""

CLIENTS: list[type[XipSign] | type[AsyncXipSign]] = [XipSign, AsyncXipSign]

UNAUTHORIZED = {"error": {"code": "unauthorized", "message": "Use a key.", "request_id": "req_1"}}
NOT_FOUND = {"error": {"code": "not_found", "message": "No envelope.", "request_id": "req_2"}}

PROXY = "http://proxy.lender.example:3128"
"""A proxy the environment names, made for the spec."""


def snake(operation_id: str) -> str:
    """An operation id in snake case, as a method names it."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", operation_id).lower()


class Server:
    """A stand-in for the API: it keeps each request it is sent and answers each the same."""

    def __init__(self, status: int, body: object, headers: dict[str, str] | None = None) -> None:
        self.status = status
        self.body = body
        self.headers = headers or {}
        self.requests: list[httpx2.Request] = []

    def answer(self) -> httpx2.Response:
        """The answer each request gets: the body as JSON, with the headers."""
        return httpx2.Response(self.status, json=self.body, headers=self.headers)

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return self.answer()

    def transport(self) -> httpx2.MockTransport:
        """The transport a client sends through to reach this server."""
        return httpx2.MockTransport(self)


class Gateway(Server):
    """A stand-in for what can answer in the API's place, such as a gateway: the same bytes."""

    def __init__(self, status: int, content: bytes, headers: dict[str, str]) -> None:
        super().__init__(status, None, headers)
        self.content = content

    def answer(self) -> httpx2.Response:
        return httpx2.Response(self.status, content=self.content, headers=self.headers)


async def awaited(awaitable: Any) -> Any:
    """What `awaitable` answers."""
    return await awaitable


def called(client: XipSign | AsyncXipSign, operation_id: str, *args: Any, **kwargs: Any) -> Any:
    """What the method of `client` for `operation_id` answers, awaited where it is async."""
    result = getattr(client, snake(operation_id))(*args, **kwargs)
    return asyncio.run(awaited(result)) if inspect.isawaitable(result) else result


def model_of(reference: str) -> Any:
    """The generated model a `$ref` of the document names."""
    return getattr(models, reference.rsplit("/", 1)[-1])


def arguments_of(
    verb_path_operation: tuple[str, str, dict[str, Any]],
) -> tuple[list[Any], dict[str, Any]]:
    """The arguments that call an operation with the document's own example as its body."""
    _, path, operation = verb_path_operation
    args: list[Any] = [ENVELOPE_ID] if "{id}" in path else []
    kwargs: dict[str, Any] = {}
    if any(p.get("$ref", "").endswith("/IdempotencyKey") for p in operation.get("parameters", [])):
        kwargs["idempotency_key"] = IDEMPOTENCY_KEY
    if "requestBody" in operation:
        content = operation["requestBody"]["content"]["application/json"]
        kwargs["body"] = model_of(content["schema"]["$ref"]).from_dict(content["example"])
    return args, kwargs


def success_of(operation: dict[str, Any]) -> tuple[int, Any, Any]:
    """An operation's success: its status, the model it answers and its example."""
    status, answer = next((s, a) for s, a in operation["responses"].items() if s.startswith("2"))
    content = answer["content"]["application/json"]
    return int(status), model_of(content["schema"]["$ref"]), content["example"]


def proxied(client_class: type[XipSign] | type[AsyncXipSign], base_url: str) -> tuple[bool, bool]:
    """
    For a client of `base_url`: whether it reads the environment's settings, and whether a request
    to `base_url` goes through a proxy rather than straight to it.
    """
    if client_class is XipSign:
        with XipSign(api_key=KEY, base_url=base_url) as client:
            held = client._client.get_httpx_client()
            through = held._transport_for_url(httpx2.URL(base_url)) is not held._transport
            return held.trust_env, through

    async def inspected() -> tuple[bool, bool]:
        async with AsyncXipSign(api_key=KEY, base_url=base_url) as client:
            held = client._client.get_async_httpx_client()
            through = held._transport_for_url(httpx2.URL(base_url)) is not held._transport
            return held.trust_env, through

    return asyncio.run(inspected())


ENVELOPE = success_of(OPERATIONS["getEnvelope"][2])[2]
"""The document's own example of an envelope."""

LOOK_ALIKE = {"error": {"code": 1, "message": True, "request_id": 5}}
"""A refusal of the API's shape whose members aren't strings, which no refusal of the API's is."""

UNREADABLE = [
    pytest.param(503, b"<html><body>Service Unavailable</body></html>", id="a gateway's page, 503"),
    pytest.param(
        500, b"<html><body>Internal Server Error</body></html>", id="a gateway's page, 500"
    ),
    pytest.param(200, b"", id="an empty body"),
    pytest.param(404, f"{json.dumps(NOT_FOUND)},{json.dumps(NOT_FOUND)}".encode(), id="two values"),
    pytest.param(503, json.dumps({"message": "Service Unavailable"}).encode(), id="another shape"),
    pytest.param(404, json.dumps([NOT_FOUND]).encode(), id="an array"),
    pytest.param(200, b"null", id="null"),
    pytest.param(200, json.dumps({**ENVELOPE, "title": 5}).encode(), id="a member of another type"),
    pytest.param(404, json.dumps(LOOK_ALIKE).encode(), id="the look-alike"),
    pytest.param(
        404,
        json.dumps({"error": {**NOT_FOUND["error"], "message": True}}).encode(),
        id="a look-alike with the API's code",
    ),
    pytest.param(
        404, json.dumps(NOT_FOUND).encode()[:-1] + b', "wait": NaN}', id="NaN, which isn't JSON"
    ),
    pytest.param(418, json.dumps(NOT_FOUND).encode(), id="a status the document doesn't name"),
    pytest.param(599, json.dumps(NOT_FOUND).encode(), id="a status HTTP doesn't name"),
    pytest.param(302, b"", id="a redirect"),
]
"""Answers that aren't the API's: a status, and its body as it comes."""


@pytest.mark.parametrize("client_class", CLIENTS)
def test_has_one_method_for_each_operation_of_the_document(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    methods = {
        name
        for name, member in inspect.getmembers(client_class, inspect.isfunction)
        if not name.startswith("_") and name not in {"close", "aclose"}
    }

    assert methods == {snake(operation_id) for operation_id in OPERATIONS}
    for operation_id in OPERATIONS:
        is_async = inspect.iscoroutinefunction(getattr(client_class, snake(operation_id)))
        assert is_async == (client_class is AsyncXipSign)


def test_names_the_version_and_the_server_the_document_names() -> None:
    assert API_VERSION == DOCUMENT["info"]["version"]
    assert BASE_URL == DOCUMENT["servers"][0]["url"]


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_sends_each_operation_as_the_document_names_it_and_answers_its_model(
    client_class: type[XipSign] | type[AsyncXipSign], operation_id: str
) -> None:
    verb, path, operation = OPERATIONS[operation_id]
    status, model, example = success_of(operation)
    server = Server(status, example)
    client = client_class(api_key=KEY, transport=server.transport())
    args, kwargs = arguments_of(OPERATIONS[operation_id])

    response = called(client, operation_id, *args, **kwargs)

    [request] = server.requests
    assert request.method == verb.upper()
    assert request.url.host == httpx2.URL(BASE_URL).host
    assert request.url.path == path.replace("{id}", ENVELOPE_ID)
    assert request.headers["authorization"] == f"Bearer {KEY}"
    assert request.headers["xip-version"] == API_VERSION
    assert request.headers.get("idempotency-key") == kwargs.get("idempotency_key")
    if "body" in kwargs:
        assert set(json.loads(request.content)) == set(
            operation["requestBody"]["content"]["application/json"]["example"]
        )
    assert response.status_code == status
    assert isinstance(response.parsed, model)


@pytest.mark.parametrize("client_class", CLIENTS)
def test_sends_a_lists_state_cursor_and_limit_as_its_query(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    status, _, page = success_of(OPERATIONS["listEnvelopes"][2])
    server = Server(status, page)
    client = client_class(api_key=KEY, transport=server.transport())

    response = called(
        client,
        "listEnvelopes",
        state=models.ListEnvelopesState(page["data"][0]["state"]),
        ending_before=page["previous_cursor"],
        limit=20,
    )

    [request] = server.requests
    assert dict(request.url.params) == {
        "state": page["data"][0]["state"],
        "ending_before": page["previous_cursor"],
        "limit": "20",
    }
    assert isinstance(response.parsed, models.EnvelopePage)
    assert response.parsed.previous_cursor == page["previous_cursor"]


@pytest.mark.parametrize("client_class", CLIENTS)
def test_answers_a_refusal_as_the_apis_error(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    client = client_class(api_key=KEY, transport=Server(404, NOT_FOUND).transport())

    response = called(client, "getEnvelope", ENVELOPE_ID)

    assert response.status_code == 404
    assert isinstance(response.parsed, models.Error)
    assert response.parsed.error.code == models.ErrorErrorCode.NOT_FOUND


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("status", "code"), [(429, "rate_limit_exceeded"), (503, "service_unavailable")]
)
def test_keeps_the_headers_of_the_apis_own_refusal_retry_after_among_them(
    client_class: type[XipSign] | type[AsyncXipSign], status: int, code: str
) -> None:
    refusal = {
        "error": {"code": code, "message": "Try again in 30 seconds.", "request_id": "req_3"}
    }
    server = Server(status, refusal, {"retry-after": "30"})
    client = client_class(api_key=KEY, transport=server.transport())

    response = called(client, "getEnvelope", ENVELOPE_ID)

    assert response.status_code == status
    assert isinstance(response.parsed, models.Error)
    assert response.parsed.error.code == code
    assert response.headers["retry-after"] == "30"


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(("status", "content"), UNREADABLE)
def test_raises_with_the_status_headers_and_body_where_the_answer_is_not_the_apis(
    client_class: type[XipSign] | type[AsyncXipSign], status: int, content: bytes
) -> None:
    headers = {"content-type": "text/html", "retry-after": "30"}
    client = client_class(api_key=KEY, transport=Gateway(status, content, headers).transport())

    with pytest.raises(UnreadableAnswerError) as raised:
        called(client, "getEnvelope", ENVELOPE_ID)

    assert str(raised.value) == ANSWER_UNREADABLE
    assert raised.value.status_code == status
    assert raised.value.headers["retry-after"] == "30"
    assert raised.value.content == content
    assert raised.value.__cause__ is None
    assert raised.value.__context__ is None


@pytest.mark.parametrize("client_class", CLIENTS)
def test_sends_to_the_base_url_it_is_given_with_the_key_of_its_own_client(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    first, second = Server(404, NOT_FOUND), Server(404, NOT_FOUND)
    other_key = KEY_PREFIX + "b2" * 16
    one = client_class(
        api_key=KEY, base_url="https://api.lender.example", transport=first.transport()
    )
    two = client_class(api_key=other_key, transport=second.transport())

    called(one, "getEnvelope", ENVELOPE_ID)
    called(two, "getEnvelope", ENVELOPE_ID)

    assert first.requests[0].url.host == "api.lender.example"
    assert first.requests[0].headers["authorization"] == f"Bearer {KEY}"
    assert second.requests[0].url.host == httpx2.URL(BASE_URL).host
    assert second.requests[0].headers["authorization"] == f"Bearer {other_key}"


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("base_url", "host"),
    [
        ("https://api.lender.example", "api.lender.example"),
        ("http://localhost:8080", "localhost"),
        ("http://127.0.0.1:8080", "127.0.0.1"),
        ("http://127.9.9.9", "127.9.9.9"),
        ("http://[::1]:8080", "::1"),
    ],
)
def test_sends_its_key_over_https_or_over_http_on_this_machine(
    client_class: type[XipSign] | type[AsyncXipSign], base_url: str, host: str
) -> None:
    server = Server(404, NOT_FOUND)
    client = client_class(api_key=KEY, base_url=base_url, transport=server.transport())

    called(client, "getEnvelope", ENVELOPE_ID)

    [request] = server.requests
    assert request.url.host == host
    assert request.headers["authorization"] == f"Bearer {KEY}"


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    "base_url",
    [
        "http://api.lender.example",
        "http://localhost.lender.example",
        "http://localhost@api.lender.example",
        "http://127.1",
        "http://0.0.0.0",
        "http://[::ffff:127.0.0.1]",
        "ftp://localhost",
        "https://",
        "api.lender.example",
        "",
        "http://[::1",
        None,
    ],
)
def test_refuses_a_base_url_that_is_neither_https_nor_http_on_this_machine(
    client_class: type[XipSign] | type[AsyncXipSign], base_url: object
) -> None:
    with pytest.raises(ValueError) as raised:
        client_class(api_key=KEY, base_url=cast(Any, base_url))

    assert str(raised.value) == BASE_URL_NOT_HTTPS


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("base_url", "through_a_proxy"),
    [
        ("http://localhost:8080", False),
        ("http://127.0.0.1:8080", False),
        ("http://[::1]:8080", False),
        ("https://api.lender.example", True),
    ],
)
def test_sends_over_http_through_no_proxy_the_environment_names(
    client_class: type[XipSign] | type[AsyncXipSign],
    base_url: str,
    through_a_proxy: bool,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for scheme in ("http", "https", "all"):
        monkeypatch.setenv(f"{scheme}_proxy", PROXY)
        monkeypatch.setenv(f"{scheme.upper()}_PROXY", PROXY)
    monkeypatch.delenv("no_proxy", raising=False)
    monkeypatch.delenv("NO_PROXY", raising=False)

    reads_the_environment, through = proxied(client_class, base_url)

    assert reads_the_environment is through_a_proxy
    assert through is through_a_proxy


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("timeout", "expected"),
    [
        (None, {"connect": None, "read": None, "write": None, "pool": None}),
        (5, {"connect": 5.0, "read": 5.0, "write": 5.0, "pool": 5.0}),
    ],
)
def test_waits_as_long_as_it_is_told_at_each_step(
    client_class: type[XipSign] | type[AsyncXipSign],
    timeout: float | None,
    expected: dict[str, float | None],
) -> None:
    server = Server(404, NOT_FOUND)
    client = client_class(api_key=KEY, timeout=timeout, transport=server.transport())

    called(client, "getEnvelope", ENVELOPE_ID)

    assert server.requests[0].extensions["timeout"] == expected


@pytest.mark.parametrize("client_class", CLIENTS)
def test_waits_as_long_as_the_config_says_where_it_is_told_nothing(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    server = Server(404, NOT_FOUND)
    client = client_class(api_key=KEY, transport=server.transport())

    called(client, "getEnvelope", ENVELOPE_ID)

    seconds = float(REQUEST_TIMEOUT_SECONDS)
    assert server.requests[0].extensions["timeout"] == {
        "connect": seconds,
        "read": seconds,
        "write": seconds,
        "pool": seconds,
    }


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    "api_key",
    ["", "   ", "key\nvalue", "key\x00", "kéy", None, 5, b"key"],
)
def test_needs_a_key_a_request_can_carry_and_never_quotes_the_one_it_is_given(
    client_class: type[XipSign] | type[AsyncXipSign], api_key: object
) -> None:
    with pytest.raises(TypeError) as raised:
        client_class(api_key=cast(Any, api_key))

    assert str(raised.value) == API_KEY_MISSING


@pytest.mark.parametrize("client_class", CLIENTS)
def test_shows_no_key_where_a_client_a_response_or_a_failure_is_printed(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    def refuse(request: httpx2.Request) -> httpx2.Response:
        raise httpx2.ConnectError("refused", request=request)

    client = client_class(api_key=KEY, transport=Server(401, UNAUTHORIZED).transport())
    response = called(client, "getEnvelope", ENVELOPE_ID)
    refused = client_class(api_key=KEY, transport=httpx2.MockTransport(refuse))
    with pytest.raises(httpx2.ConnectError) as raised:
        called(refused, "getEnvelope", ENVELOPE_ID)
    held = [client, client._client, response, response.parsed]
    shown = "\n".join(
        [f"{thing!s} {thing!r}" for thing in held] + traceback.format_exception(raised.value)
    )

    assert KEY not in shown
    assert KEY.removeprefix(KEY_PREFIX) not in shown


@pytest.mark.parametrize("client_class", CLIENTS)
def test_shows_no_key_where_an_answer_that_echoes_it_is_printed(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    def echo(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(502, content=request.headers["authorization"].encode())

    client = client_class(api_key=KEY, transport=httpx2.MockTransport(echo))
    with pytest.raises(UnreadableAnswerError) as raised:
        called(client, "getEnvelope", ENVELOPE_ID)
    shown = "\n".join(
        [f"{raised.value!s} {raised.value!r} {raised.value.args}"]
        + traceback.format_exception(raised.value)
    )

    assert KEY.encode() in raised.value.content
    assert KEY not in shown
    assert KEY.removeprefix(KEY_PREFIX) not in shown
