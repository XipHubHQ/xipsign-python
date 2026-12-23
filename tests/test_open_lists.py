"""
A value the API's lists don't hold yet, such as a later version's error code, status or event type,
reads as the list's `UNKNOWN` case, which keeps the value, so an answer or an event still reads. A
value that isn't a string is no value of a list, and is refused.
"""

import json
import time
from datetime import date
from typing import Any

import pytest
from test_client import (
    CLIENTS,
    ENVELOPE,
    ENVELOPE_ID,
    KEY,
    OPERATIONS,
    TOKEN,
    Server,
    arguments_of,
    called,
    success_of,
)
from test_webhooks import EVENT, SECRET, headers_of

from xipsign import AsyncXipSign, UnreadableAnswerError, XipSign, models, verify_webhook


def answer_of(client_class: type[XipSign] | type[AsyncXipSign], status: int, body: object) -> Any:
    """What `get_envelope` answers where the API answers `status` with `body`."""
    client = client_class(api_key=KEY, transport=Server(status, body).transport())
    return called(client, "getEnvelope", ENVELOPE_ID)


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("code", "case"),
    [("parameter_unknown", "PARAMETER_UNKNOWN"), ("envelope_archived", "UNKNOWN")],
)
def test_reads_an_error_code_the_list_does_not_hold_as_unknown_keeping_it(
    client_class: type[XipSign] | type[AsyncXipSign], code: str, case: str
) -> None:
    refusal = {"error": {"code": code, "message": "Check the request.", "request_id": "req_4"}}

    response = answer_of(client_class, 400, refusal)

    assert isinstance(response.parsed, models.Error)
    assert isinstance(response.parsed.error.code, models.ErrorErrorCode)
    assert response.parsed.error.code.name == case
    assert response.parsed.error.code.value == code


@pytest.mark.parametrize("client_class", CLIENTS)
def test_reads_a_status_the_list_does_not_hold_as_unknown_and_writes_it_back(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    response = answer_of(client_class, 200, {**ENVELOPE, "status": "archived"})

    assert isinstance(response.parsed, models.Envelope)
    assert isinstance(response.parsed.status, models.EnvelopeStatus)
    assert response.parsed.status.name == "UNKNOWN"
    assert response.parsed.status.value == "archived"
    assert response.parsed.to_dict()["status"] == "archived"


def test_passes_a_signed_event_of_a_type_the_list_does_not_hold_as_unknown() -> None:
    body = json.dumps({**EVENT, "type": "envelope.archived"})

    event = verify_webhook(body=body, headers=headers_of(body, int(time.time())), secret=SECRET)

    assert isinstance(event, models.WebhookEvent)
    assert isinstance(event.type_, models.WebhookEventType)
    assert event.type_.name == "UNKNOWN"
    assert event.type_.value == "envelope.archived"


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize("value", [5, True, None, ["archived"], {"status": "archived"}])
def test_refuses_an_answer_whose_list_value_is_not_a_string(
    client_class: type[XipSign] | type[AsyncXipSign], value: object
) -> None:
    with pytest.raises(UnreadableAnswerError):
        answer_of(client_class, 200, {**ENVELOPE, "status": value})


@pytest.mark.parametrize("client_class", CLIENTS)
def test_reads_a_role_the_list_does_not_hold_and_a_member_added_later(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    recipient = {**ENVELOPE["recipients"][0], "role": "witness", "note": "added later"}

    response = answer_of(
        client_class, 200, {**ENVELOPE, "recipients": [recipient], "note": "added later"}
    )

    assert isinstance(response.parsed, models.Envelope)
    [read] = response.parsed.recipients
    assert isinstance(read.role, models.EnvelopeRecipientsItemRole)
    assert (read.role.name, read.role.value) == ("UNKNOWN", "witness")


def test_reads_an_events_role_status_and_member_added_later() -> None:
    recipient = {
        **ENVELOPE["recipients"][0],
        "role": "witness",
        "status": "waiting",
        "note": "added later",
    }
    data = {**EVENT["data"], "recipients": [recipient]}
    body = json.dumps({**EVENT, "data": data, "note": "added later"})

    event = verify_webhook(body=body, headers=headers_of(body, int(time.time())), secret=SECRET)

    assert isinstance(event, models.WebhookEvent)
    [read] = event.data.recipients
    assert (read.role.value, read.status.value) == ("witness", "waiting")


@pytest.mark.parametrize("client_class", CLIENTS)
def test_reads_an_event_type_the_list_does_not_hold_in_a_webhooks_answer(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    status, _, made = success_of(OPERATIONS["createWebhook"][2])
    transport = Server(status, {**made, "events": ["recipient.viewed"]}).transport()
    client = client_class(api_key=TOKEN, transport=transport)
    args, kwargs = arguments_of(OPERATIONS["createWebhook"])

    response = called(client, "createWebhook", *args, **kwargs)

    [read] = response.parsed.events
    assert (read.name, read.value) == ("UNKNOWN", "recipient.viewed")
    assert response.parsed.to_dict()["events"] == ["recipient.viewed"]


@pytest.mark.parametrize("client_class", CLIENTS)
def test_reads_a_fields_kind_the_list_does_not_hold(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    waiting = success_of(OPERATIONS["getSigningRequest"][2])[2]
    fields = [{**waiting["fields"][0], "kind": "stamp", "note": "added later"}]
    transport = Server(200, {**waiting, "fields": fields}).transport()
    client = client_class(api_key=KEY, transport=transport)

    response = called(client, "getSigningRequest", ENVELOPE_ID)

    [field] = response.parsed.fields
    assert field.kind.value == "stamp"


def filled_with(
    client_class: type[XipSign] | type[AsyncXipSign], kind: str, value: dict[str, object]
) -> Any:
    """The value read of a field of `kind` that another recipient filled with `value`."""
    waiting = success_of(OPERATIONS["getSigningRequest"][2])[2]
    filled = [{**waiting["filled"][0], "kind": kind, "value": value}]
    transport = Server(200, {**waiting, "filled": filled}).transport()
    client = client_class(api_key=TOKEN, transport=transport)
    [read] = called(client, "getSigningRequest", ENVELOPE_ID).parsed.filled
    return read.value


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("kind", "value", "member", "held"),
    [
        ("text", {"kind": "text", "text": "$250,000"}, "text", "$250,000"),
        ("date", {"kind": "day", "day": "2026-12-10"}, "day", date(2026, 12, 10)),
        ("checkbox", {"kind": "checkbox", "checked": True}, "checked", True),
        ("attachment", {"kind": "file", "name": "Utility bill.pdf"}, "name", "Utility bill.pdf"),
        (
            "signature",
            {"kind": "mark", "mark_sha256": "c" * 64, "signer": {"name": "Jordan Reyes"}},
            "mark_sha256",
            "c" * 64,
        ),
    ],
    ids=["text", "day", "checkbox", "file", "mark"],
)
def test_reads_a_filled_value_of_each_kind_by_that_kinds_own_members_alone(
    client_class: type[XipSign] | type[AsyncXipSign],
    kind: str,
    value: dict[str, object],
    member: str,
    held: object,
) -> None:
    read = filled_with(client_class, kind, value)

    assert not isinstance(read, models.UnknownValue)
    assert getattr(read, member) == held
    assert read.to_dict() == value
    with pytest.raises(UnreadableAnswerError):
        filled_with(client_class, kind, {"kind": value["kind"], "stars": 5})


@pytest.mark.parametrize("client_class", CLIENTS)
def test_keeps_a_filled_value_of_a_kind_added_later_and_refuses_one_whose_kind_is_no_text(
    client_class: type[XipSign] | type[AsyncXipSign],
) -> None:
    later: dict[str, object] = {"kind": "rating", "stars": 5}

    read = filled_with(client_class, "rating", later)

    assert isinstance(read, models.UnknownValue)
    assert read.kind == "rating"
    assert read.to_dict() == later
    with pytest.raises(UnreadableAnswerError):
        filled_with(client_class, "text", {"kind": 5, "text": "$250,000"})
