"""
The check that a webhook came from XipSign, against deliveries signed as XipSign's server signs
them: `v1,` and the base64 HMAC-SHA256, under the secret's bytes, of `{id}.{timestamp}.{body}`, one
for each active secret, separated by a space.
"""

import base64
import hashlib
import hmac
import json
import time
import traceback
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from typing import Any, cast

import httpx2
import pytest
from test_client import DOCUMENT

from xipsign import (
    API_VERSION,
    WEBHOOK_TOLERANCE_SECONDS,
    WebhookVerificationError,
    models,
    verify_webhook,
)
from xipsign.messages import WEBHOOK_UNVERIFIED

SECRET = "whsec_" + base64.b64encode(bytes([7]) * 32).decode()
"""A signing secret as XipSign writes it, `whsec_` and 32 bytes in base64, made for the spec."""

OTHER_SECRET = "whsec_" + base64.b64encode(bytes([9]) * 32).decode()

NOW = int(datetime(2026, 12, 11, 23, 30, tzinfo=UTC).timestamp())
"""The clock every spec reads, in Unix seconds."""

EVENT_ID = "01KC4V8N2Q6R9T3W5X7Y0Z1A2B"
ENVELOPE_ID = "01KC4V8N2Q6R9T3W5X7Y0Z1A2C"
RECIPIENT_ID = "01KC4V8N2Q6R9T3W5X7Y0Z1A2D"

EVENT: dict[str, Any] = {
    "id": EVENT_ID,
    "type": "envelope.completed",
    "api_version": API_VERSION,
    "created_at": "2026-12-11T23:29:58.000Z",
    "data": {
        "id": ENVELOPE_ID,
        "title": "Closing agreement, 12 Alder Court",
        "status": "completed",
        "seal_failure": None,
        "sealed_copy": {
            "size_bytes": 1024,
            "sha256": "a" * 64,
            "sealed_at": "2026-12-11T23:29:58.000Z",
        },
        "routing": "in_order",
        "created_at": "2026-12-11T23:02:11.000Z",
        "expires_at": "2027-01-09T14:02:11.000Z",
        "documents": [],
        "recipients": [],
    },
}
BODY = json.dumps(EVENT)


@pytest.fixture(autouse=True)
def pinned_clock(monkeypatch: pytest.MonkeyPatch) -> None:
    """Every spec reads the same moment."""
    monkeypatch.setattr(time, "time", lambda: float(NOW))


def signature_under(secret: str, webhook_id: str, timestamp: int, body: str | bytes) -> str:
    """The `v1` signature XipSign's server sends for `body` under one secret."""
    raw = body.encode() if isinstance(body, str) else body
    signed = f"{webhook_id}.{timestamp}.".encode() + raw
    key = base64.b64decode(secret.removeprefix("whsec_"))
    return "v1," + base64.b64encode(hmac.new(key, signed, hashlib.sha256).digest()).decode()


def headers_of(
    body: str | bytes = BODY, timestamp: int = NOW, secrets: Sequence[str] = (SECRET,)
) -> dict[str, str]:
    """A delivery of `body` signed under `secrets` at `timestamp`, as its headers carry it."""
    return {
        "webhook-id": "msg_1",
        "webhook-timestamp": str(timestamp),
        "webhook-signature": " ".join(
            signature_under(secret, "msg_1", timestamp, body) for secret in secrets
        ),
    }


def refusal_of(call: Callable[[], object]) -> WebhookVerificationError:
    """What `call` raises, which must be a `WebhookVerificationError`."""
    with pytest.raises(WebhookVerificationError) as raised:
        call()
    return raised.value


def test_answers_the_event_of_a_signed_delivery_in_any_form_of_body_and_headers() -> None:
    headers = headers_of()
    capitalized = {name.title(): value for name, value in headers.items()}
    forms: list[dict[str, Any]] = [
        {"body": BODY, "headers": headers},
        {"body": BODY.encode(), "headers": httpx2.Headers(headers)},
        {"body": bytearray(BODY.encode()), "headers": capitalized},
        {"body": memoryview(BODY.encode()), "headers": capitalized},
    ]

    for form in forms:
        event = verify_webhook(secret=SECRET, **form)

        assert isinstance(event, models.WebhookEvent)
        assert event.id == EVENT_ID
        assert event.type_.value == "envelope.completed"
        assert event.api_version.value == API_VERSION
        assert event.created_at == datetime(2026, 12, 11, 23, 29, 58, tzinfo=UTC)
        assert event.data.id == ENVELOPE_ID
        assert event.data.status.value == "completed"


def test_takes_a_signature_under_any_secret_it_was_sent_under_and_any_secret_you_hold() -> None:
    both = headers_of(BODY, NOW, (OTHER_SECRET, SECRET))
    as_list: dict[str, str | Sequence[str]] = {
        **both,
        "webhook-signature": both["webhook-signature"].split(" "),
    }
    forms: list[dict[str, Any]] = [
        {"headers": both, "secret": SECRET},
        {"headers": as_list, "secret": SECRET},
        {"headers": headers_of(), "secret": [OTHER_SECRET, SECRET]},
        {"headers": headers_of(), "secret": (OTHER_SECRET, SECRET)},
    ]

    for form in forms:
        assert verify_webhook(body=BODY, **form).id == EVENT_ID


@pytest.mark.parametrize("tolerance", [None, 60, 0])
def test_takes_a_timestamp_as_far_from_now_as_its_tolerance_either_way_and_no_farther(
    tolerance: int | None,
) -> None:
    edge = WEBHOOK_TOLERANCE_SECONDS if tolerance is None else tolerance
    options: dict[str, Any] = {} if tolerance is None else {"tolerance_seconds": tolerance}

    def at(timestamp: int) -> Callable[[], object]:
        return lambda: verify_webhook(
            body=BODY, headers=headers_of(BODY, timestamp), secret=SECRET, **options
        )

    for timestamp in (NOW - edge, NOW + edge):
        assert at(timestamp)() is not None
    for timestamp in (NOW - edge - 1, NOW + edge + 1):
        assert refusal_of(at(timestamp)).reason == "timestamp_outside_tolerance"


def test_refuses_a_delivery_it_cannot_verify_saying_why_in_its_one_message() -> None:
    headers = headers_of()
    signature = headers["webhook-signature"]

    def delivery(**changes: Any) -> Callable[[], object]:
        options: dict[str, Any] = {"body": BODY, "headers": headers, "secret": SECRET, **changes}
        return lambda: verify_webhook(**options)

    def without(name: str) -> Callable[[], object]:
        return delivery(headers={key: value for key, value in headers.items() if key != name})

    def changed(name: str, value: str) -> Callable[[], object]:
        return delivery(headers={**headers, name: value})

    cases: list[tuple[str, Callable[[], object]]] = [
        ("secret_invalid", delivery(secret=SECRET.removeprefix("whsec_"))),
        ("secret_invalid", delivery(secret="whsec_not base64")),
        ("secret_invalid", delivery(secret="whsec_")),
        ("secret_invalid", delivery(secret=[])),
        ("secret_invalid", delivery(secret=[SECRET, "whsec_"])),
        ("tolerance_invalid", delivery(tolerance_seconds=-1)),
        ("tolerance_invalid", delivery(tolerance_seconds=float("nan"))),
        ("tolerance_invalid", delivery(tolerance_seconds=float("inf"))),
        ("tolerance_invalid", delivery(tolerance_seconds="300")),
        ("tolerance_invalid", delivery(tolerance_seconds=True)),
        ("headers_missing", without("webhook-id")),
        ("headers_missing", without("webhook-timestamp")),
        ("headers_missing", without("webhook-signature")),
        ("headers_missing", changed("webhook-id", "")),
        ("timestamp_invalid", changed("webhook-timestamp", "1.5")),
        ("timestamp_invalid", changed("webhook-timestamp", "-1")),
        ("timestamp_invalid", changed("webhook-timestamp", "²")),
        ("timestamp_outside_tolerance", changed("webhook-timestamp", "9" * 5000)),
        ("body_invalid", delivery(body=cast(Any, EVENT))),
        ("body_invalid", delivery(body="\ud800")),
        ("signature_mismatch", delivery(body=f"{BODY} ")),
        ("signature_mismatch", delivery(secret=OTHER_SECRET)),
        ("signature_mismatch", changed("webhook-id", "msg_2")),
        ("signature_mismatch", changed("webhook-signature", signature.replace("v1,", "v2,"))),
        ("signature_mismatch", changed("webhook-signature", "v1,not base64")),
        ("signature_mismatch", changed("webhook-signature", "v1")),
    ]

    for reason, call in cases:
        refusal = refusal_of(call)

        assert refusal.reason == reason
        assert str(refusal) == WEBHOOK_UNVERIFIED


@pytest.mark.parametrize(
    "body",
    [
        "not JSON",
        "[]",
        json.dumps({"id": EVENT_ID}),
        json.dumps({**EVENT, "type": ["recipient.signed"]}),
        json.dumps(
            {**EVENT, "data": {k: v for k, v in EVENT["data"].items() if k != "sealed_copy"}}
        ),
    ],
)
def test_refuses_a_body_xipsign_signed_that_is_not_an_event(body: str) -> None:
    refusal = refusal_of(lambda: verify_webhook(body=body, headers=headers_of(body), secret=SECRET))

    assert refusal.reason == "body_invalid"


def test_refuses_a_body_xipsign_signed_that_is_not_utf_8() -> None:
    body = b"\xff\xfe{}"

    refusal = refusal_of(lambda: verify_webhook(body=body, headers=headers_of(body), secret=SECRET))

    assert refusal.reason == "body_invalid"


def test_a_refusal_never_shows_a_secret_or_a_signature() -> None:
    headers = headers_of()
    refusal = refusal_of(lambda: verify_webhook(body=f"{BODY} ", headers=headers, secret=SECRET))
    shown = "".join(traceback.format_exception(refusal)) + repr(refusal) + str(refusal.args)

    assert SECRET.removeprefix("whsec_") not in shown
    assert headers["webhook-signature"].removeprefix("v1,") not in shown


def example_of(name: str) -> dict[str, Any]:
    """The document's own example of the event `name`."""
    body = DOCUMENT["webhooks"][name]["post"]["requestBody"]
    example: dict[str, Any] = body["content"]["application/json"]["example"]
    return example


@pytest.mark.parametrize("name", sorted(DOCUMENT["webhooks"]))
def test_answers_every_event_of_the_document_as_one_type_with_the_recipient_it_names(
    name: str,
) -> None:
    example = example_of(name)
    body = json.dumps(example)

    event = verify_webhook(body=body, headers=headers_of(body), secret=SECRET)

    assert type(event) is models.WebhookEvent
    assert event.type_ in list(models.WebhookEventType)
    assert event.type_.value == name
    assert event.recipient_id == example["data"].get("recipient_id")
    assert event.to_dict()["data"].get("recipient_id") == example["data"].get("recipient_id")
    assert models.WebhookEvent.from_dict(event.to_dict()) == event


def test_names_the_recipient_who_handed_their_turn_on_whose_row_names_who_has_it_now() -> None:
    body = json.dumps(example_of("recipient.handed_off"))

    event = verify_webhook(body=body, headers=headers_of(body), secret=SECRET)

    [handed_on] = [row for row in event.data.recipients if row.id == event.recipient_id]
    [now] = [row for row in event.data.recipients if row.id == handed_on.handed_off_to]
    assert handed_on.status.value == "handed_off"
    assert handed_on.handed_off_at is not None
    assert now.status.value == "pending"


@pytest.mark.parametrize(
    "held",
    [{}, {"recipient_id": None}, {"recipient_id": 5}, {"recipient_id": [RECIPIENT_ID]}],
    ids=["none", "null", "a number", "a list"],
)
def test_reads_an_event_whose_recipient_id_is_no_text_and_names_no_recipient(
    held: dict[str, object],
) -> None:
    body = json.dumps({**EVENT, "type": "recipient.signed", "data": {**EVENT["data"], **held}})

    event = verify_webhook(body=body, headers=headers_of(body), secret=SECRET)

    assert event.type_ == models.WebhookEventType.RECIPIENT_SIGNED
    assert event.recipient_id is None
    assert event.data.additional_properties == held


def test_names_the_recipient_of_an_event_of_a_type_added_later() -> None:
    data = {**EVENT["data"], "recipient_id": RECIPIENT_ID}
    body = json.dumps({**EVENT, "type": "recipient.reminded", "data": data})

    event = verify_webhook(body=body, headers=headers_of(body), secret=SECRET)

    assert (event.type_.name, event.type_.value) == ("UNKNOWN", "recipient.reminded")
    assert event.recipient_id == RECIPIENT_ID
