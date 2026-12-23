"""
A link that opens an envelope or a document to whoever holds it, and a webhook's secret, show as `*`
where the answer that holds one is printed, and the answer still gives it.
"""

from typing import Any

import pytest
from test_client import CLIENTS, KEY, OPERATIONS, Server, arguments_of, called, success_of

from xipsign import AsyncXipSign, XipSign

CREDENTIALS: list[tuple[str, tuple[str | int, ...], str]] = [
    ("createDraft", (), "prepare_url"),
    ("createSigningSession", (), "embed_url"),
    ("createWebhook", (), "secret"),
    ("getSealedCopy", (), "url"),
    ("getSigningRequest", ("documents", 0, "link"), "url"),
]
"""Each credential of an answer: its operation, the path to the object that holds it, its member."""


def within(value: Any, path: tuple[str | int, ...]) -> Any:
    """What stands at `path` in `value`: a model, or what its JSON reads as."""
    for step in path:
        held = isinstance(step, int) or isinstance(value, dict)
        value = value[step] if held else getattr(value, str(step))
    return value


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(("operation_id", "path", "member"), CREDENTIALS)
def test_prints_a_credential_of_an_answer_as_an_asterisk_and_still_gives_it(
    client_class: type[XipSign] | type[AsyncXipSign],
    operation_id: str,
    path: tuple[str | int, ...],
    member: str,
) -> None:
    status, _, example = success_of(OPERATIONS[operation_id][2])
    credential = within(example, (*path, member))
    client = client_class(api_key=KEY, transport=Server(status, example).transport())
    args, kwargs = arguments_of(OPERATIONS[operation_id])

    response = called(client, operation_id, *args, **kwargs)

    held = within(response.parsed, path)
    printed = [response, response.parsed, held]
    shown = "\n".join(f"{thing!s} {thing!r} {[thing]}" for thing in printed)
    assert isinstance(credential, str)
    assert credential not in shown
    assert f"{member}=*" in repr(held)
    assert repr(held) in repr(response)
    assert getattr(held, member) == credential
    assert within(response.parsed.to_dict(), (*path, member)) == credential
    assert credential.encode() in response.content


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("operation_id", "member"),
    [
        ("createDraft", "prepare_url"),
        ("createSigningSession", "embed_url"),
        ("createWebhook", "secret"),
    ],
)
def test_prints_a_credential_the_api_gives_no_second_time_as_none(
    client_class: type[XipSign] | type[AsyncXipSign], operation_id: str, member: str
) -> None:
    status, _, example = success_of(OPERATIONS[operation_id][2])
    transport = Server(status, {**example, member: None}).transport()
    client = client_class(api_key=KEY, transport=transport)
    args, kwargs = arguments_of(OPERATIONS[operation_id])

    response = called(client, operation_id, *args, **kwargs)

    assert f"{member}=None" in repr(response.parsed)
