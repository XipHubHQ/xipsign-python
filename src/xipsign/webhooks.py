"""
The check that a webhook came from XipSign: Standard Webhooks' `v1` signature, the base64
HMAC-SHA256, under your signing secret, of the request's `webhook-id`, a dot, its
`webhook-timestamp`, a dot and its body as it came. The signature is compared in constant time.
"""

import base64
import hashlib
import hmac
import json
import math
import re
import time
from collections.abc import Iterable, Sequence
from typing import Final, Literal, Protocol, TypeAlias

from ._generated.models import (
    RecipientApprovedEvent,
    RecipientHandedOffEvent,
    RecipientSignedEvent,
    WebhookEvent,
)
from .config import WEBHOOK_TOLERANCE_SECONDS
from .messages import WEBHOOK_UNVERIFIED

_SECRET_PREFIX: Final = "whsec_"
"""What a signing secret starts with, before the base64 of its key."""

_SIGNATURE_VERSION: Final = "v1"
"""The version of the scheme each signature this check takes starts with."""

_WHOLE_SECONDS: Final = re.compile(r"[0-9]+")

_RECIPIENT_EVENTS: Final[
    dict[str, type[RecipientSignedEvent | RecipientApprovedEvent | RecipientHandedOffEvent]]
] = {
    "recipient.signed": RecipientSignedEvent,
    "recipient.approved": RecipientApprovedEvent,
    "recipient.handed_off": RecipientHandedOffEvent,
}
"""The model each event of one recipient's turn is read by, by its type."""

WebhookVerificationReason: TypeAlias = Literal[
    "secret_invalid",
    "tolerance_invalid",
    "headers_missing",
    "timestamp_invalid",
    "timestamp_outside_tolerance",
    "body_invalid",
    "signature_mismatch",
]
"""Why `verify_webhook` refused a request."""


class WebhookHeaders(Protocol):
    """A request's headers: names, in any case, to values, as a `dict` holds them."""

    def items(self) -> Iterable[tuple[str, str | Sequence[str] | None]]:
        """Each header's name and value."""


WebhookBody: TypeAlias = str | bytes | bytearray | memoryview
"""A request's body as it came: its bytes, or their text."""


class WebhookVerificationError(Exception):
    """What `verify_webhook` raises: one message, with `reason` saying why."""

    reason: WebhookVerificationReason
    """Why the request wasn't taken."""

    def __init__(self, reason: WebhookVerificationReason) -> None:
        super().__init__(WEBHOOK_UNVERIFIED)
        self.reason = reason


def verify_webhook(
    *,
    body: WebhookBody,
    headers: WebhookHeaders,
    secret: str | Sequence[str],
    tolerance_seconds: float = WEBHOOK_TOLERANCE_SECONDS,
) -> WebhookEvent | RecipientSignedEvent | RecipientApprovedEvent | RecipientHandedOffEvent:
    """
    The event a webhook carries, once its signature is XipSign's under your secret and its
    `webhook-timestamp` is no further from now than the tolerance: a `RecipientSignedEvent`,
    `RecipientApprovedEvent` or `RecipientHandedOffEvent` for one recipient's turn, and a
    `WebhookEvent` for any other, one of a type the API adds later among them. Otherwise it raises
    a `WebhookVerificationError`. Take each event once: XipSign sends one that isn't taken again,
    with the same `webhook-id`.

    `body` is the request's body as it came: a body parsed as JSON and written again isn't the one
    XipSign signed. `secret` is the webhook's signing secret, `whsec_...`, or each of them while you
    hold two. `tolerance_seconds` is how far the request's `webhook-timestamp` may be from now,
    either way, 0 or more: `WEBHOOK_TOLERANCE_SECONDS` unless you give another.
    """
    keys = _keys_of(secret)
    if not _is_tolerance(tolerance_seconds):
        raise WebhookVerificationError("tolerance_invalid")
    webhook_id = _header_of(headers, "webhook-id")
    timestamp = _header_of(headers, "webhook-timestamp")
    signatures = _header_of(headers, "webhook-signature")
    if not webhook_id or not timestamp or not signatures:
        raise WebhookVerificationError("headers_missing")
    if _WHOLE_SECONDS.fullmatch(timestamp) is None:
        raise WebhookVerificationError("timestamp_invalid")
    if _seconds_from_now(timestamp) > tolerance_seconds:
        raise WebhookVerificationError("timestamp_outside_tolerance")
    raw = _bytes_of(body)
    signed = f"{webhook_id}.{timestamp}.".encode() + raw
    if not _signed_by_any(keys, signatures, signed):
        raise WebhookVerificationError("signature_mismatch")
    try:
        event = json.loads(raw.decode("utf-8"))
        return _RECIPIENT_EVENTS.get(event.get("type"), WebhookEvent).from_dict(event)
    except (ValueError, KeyError, TypeError, AttributeError):
        # The body is XipSign's, signed, and not an event this SDK reads. What the parser says
        # quotes the body, so it goes no further.
        raise WebhookVerificationError("body_invalid") from None


def _keys_of(secret: object) -> list[bytes]:
    """The HMAC key of each secret given; `secret_invalid` where one isn't `whsec_` and base64."""
    secrets: Sequence[object] = (
        [secret] if isinstance(secret, str) else secret if isinstance(secret, (list, tuple)) else []
    )
    if not secrets:
        raise WebhookVerificationError("secret_invalid")
    keys: list[bytes] = []
    for one in secrets:
        key = (
            _base64_bytes(one.removeprefix(_SECRET_PREFIX))
            if isinstance(one, str) and one.startswith(_SECRET_PREFIX)
            else None
        )
        if not key:
            raise WebhookVerificationError("secret_invalid")
        keys.append(key)
    return keys


def _is_tolerance(tolerance: object) -> bool:
    """Whether `tolerance` is a number of seconds a request may be off by: finite, 0 or more."""
    return (
        isinstance(tolerance, (int, float))
        and not isinstance(tolerance, bool)
        and math.isfinite(tolerance)
        and tolerance >= 0
    )


def _seconds_from_now(timestamp: str) -> float:
    """
    How far a timestamp of whole seconds is from now, either way, and infinitely far where it has
    more digits than a number reads.
    """
    try:
        return abs(int(time.time()) - int(timestamp))
    except ValueError:
        return math.inf


def _header_of(headers: WebhookHeaders, name: str) -> str | None:
    """A header's value, by its name in any case, or None where the request has none."""
    for key, value in headers.items():
        if key.lower() != name or value is None:
            continue
        return value if isinstance(value, str) else " ".join(value)
    return None


def _bytes_of(body: object) -> bytes:
    """The body's bytes, or `body_invalid` where it's neither bytes nor text."""
    if isinstance(body, str):
        try:
            return body.encode("utf-8")
        except UnicodeEncodeError:
            raise WebhookVerificationError("body_invalid") from None
    if isinstance(body, (bytes, bytearray, memoryview)):
        return bytes(body)
    raise WebhookVerificationError("body_invalid")


def _signed_by_any(keys: Sequence[bytes], header: str, signed: bytes) -> bool:
    """Whether any `v1` signature in the header is the HMAC of `signed` under any of the keys."""
    expected = [hmac.new(key, signed, hashlib.sha256).digest() for key in keys]
    for entry in header.split(" "):
        version, comma, encoded = entry.partition(",")
        if not comma or version != _SIGNATURE_VERSION:
            continue
        signature = _base64_bytes(encoded)
        if signature is None:
            continue
        if any(hmac.compare_digest(signature, digest) for digest in expected):
            return True
    return False


def _base64_bytes(text: str) -> bytes | None:
    """The bytes `text` holds in base64, or None where it isn't base64."""
    if len(text) % 4 != 0:
        return None
    try:
        return base64.b64decode(text, validate=True)
    except ValueError:
        return None
