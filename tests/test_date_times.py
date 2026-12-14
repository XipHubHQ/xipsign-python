"""
A date-time an answer or an event holds is read only where it is RFC 3339's, as the API writes each
one: a date, a time and an offset. Anything else is refused, so a day alone, or a time with no
offset, never reads as a moment.
"""

import json
import time
from datetime import UTC, datetime
from typing import Any

import pytest
from test_client import CLIENTS, ENVELOPE, ENVELOPE_ID, KEY, Server, called
from test_webhooks import EVENT, SECRET, headers_of

from xipsign import (
    AsyncXipSign,
    UnreadableAnswerError,
    WebhookVerificationError,
    XipSign,
    verify_webhook,
)

MOMENT = datetime(2027, 1, 9, 14, 2, 11, tzinfo=UTC)

REFUSED: list[object] = [
    "2027-01-09",
    "2027-01-09T14:02:11",
    "2027-01-09 14:02:11Z",
    "2027-01-09T14:02Z",
    "2027-01-09T14:02:11+0000",
    "20270109T140211Z",
    "2027-01-09T14:02:11.Z",
    "2027-02-30T14:02:11Z",
    "2027-01-09T24:00:00Z",
    "2027-01-09T14:02:11Z\n",
    1799503331,
]
"""Forms a date-time of RFC 3339 doesn't take: a day alone, a time with no offset or no seconds, a
space for the T, an offset with no colon, ISO 8601's basic form, a fraction with no digit, a day or
an hour no calendar holds, a line after it, and a number."""


def envelope_of(client_class: type[XipSign] | type[AsyncXipSign], envelope: object) -> Any:
    """What `get_envelope` answers where the API's answer is `envelope`."""
    client = client_class(api_key=KEY, transport=Server(200, envelope).transport())
    return called(client, "getEnvelope", ENVELOPE_ID)


def event_of(event: object) -> Any:
    """What `verify_webhook` answers for `event`, signed as XipSign signs a delivery now."""
    body = json.dumps(event)
    return verify_webhook(body=body, headers=headers_of(body, int(time.time())), secret=SECRET)


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize(
    ("written", "moment"),
    [
        ("2027-01-09T14:02:11.000Z", MOMENT),
        ("2027-01-09T14:02:11Z", MOMENT),
        ("2027-01-09t14:02:11z", MOMENT),
        ("2027-01-09T09:02:11-05:00", MOMENT),
        ("2027-01-09T14:02:11.5+00:00", MOMENT.replace(microsecond=500000)),
        ("2027-01-09T14:02:11.123456789Z", MOMENT.replace(microsecond=123456)),
    ],
)
def test_reads_an_rfc_3339_date_time_as_its_moment(
    client_class: type[XipSign] | type[AsyncXipSign], written: str, moment: datetime
) -> None:
    response = envelope_of(client_class, {**ENVELOPE, "expires_at": written})

    assert response.parsed.expires_at == moment
    assert response.parsed.expires_at.utcoffset() is not None


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize("written", REFUSED)
def test_refuses_an_answer_whose_date_time_is_not_rfc_3339s(
    client_class: type[XipSign] | type[AsyncXipSign], written: object
) -> None:
    with pytest.raises(UnreadableAnswerError):
        envelope_of(client_class, {**ENVELOPE, "expires_at": written})


@pytest.mark.parametrize("client_class", CLIENTS)
@pytest.mark.parametrize("written", REFUSED)
def test_refuses_an_answer_whose_date_time_or_null_is_not_rfc_3339s(
    client_class: type[XipSign] | type[AsyncXipSign], written: object
) -> None:
    recipients = [{**ENVELOPE["recipients"][0], "signed_at": written}]

    with pytest.raises(UnreadableAnswerError):
        envelope_of(client_class, {**ENVELOPE, "recipients": recipients})


@pytest.mark.parametrize("written", REFUSED)
def test_refuses_a_signed_event_whose_date_time_is_not_rfc_3339s(written: object) -> None:
    with pytest.raises(WebhookVerificationError) as raised:
        event_of({**EVENT, "created_at": written})

    assert raised.value.reason == "body_invalid"


def test_reads_an_events_rfc_3339_date_time_as_its_moment() -> None:
    event = event_of({**EVENT, "created_at": "2027-01-09T09:02:11-05:00"})

    assert event.created_at == MOMENT
