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

from xipsign import API_VERSION, AsyncXipSign, XipSign, models
from xipsign._document import BASE_URL
from xipsign.config import REQUEST_TIMEOUT_SECONDS
from xipsign.messages import API_KEY_MISSING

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


def snake(operation_id: str) -> str:
    """An operation id in snake case, as a method names it."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", operation_id).lower()


class Server:
    """A stand-in for the API: it keeps each request it is sent and answers each the same."""

    def __init__(self, status: int, body: object) -> None:
        self.status = status
        self.body = body
        self.requests: list[httpx2.Request] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return httpx2.Response(self.status, json=self.body)

    def transport(self) -> httpx2.MockTransport:
        """The transport a client sends through to reach this server."""
        return httpx2.MockTransport(self)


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
def test_answers_a_refusal_as_the_apis_error(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    client = client_class(api_key=KEY, transport=Server(404, NOT_FOUND).transport())

    response = called(client, "getEnvelope", ENVELOPE_ID)

    assert response.status_code == 404
    assert isinstance(response.parsed, models.Error)
    assert response.parsed.error.code == models.ErrorErrorCode.NOT_FOUND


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
