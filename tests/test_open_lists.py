"""
A value the API's lists don't hold yet, such as a later version's error code, status or event type,
reads as the list's `UNKNOWN` case, which keeps the value, so an answer or an event still reads. A
value that isn't a string is no value of a list, and is refused.
"""

import json
import time
from typing import Any

import pytest
from test_client import CLIENTS, ENVELOPE, ENVELOPE_ID, KEY, Server, called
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
