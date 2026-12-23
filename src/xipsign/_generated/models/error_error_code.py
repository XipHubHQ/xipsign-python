from enum import StrEnum
from typing import Self


class ErrorErrorCode(StrEnum):
    ALREADY_APPROVED = "already_approved"
    ALREADY_HANDED_OFF = "already_handed_off"
    ALREADY_SIGNED = "already_signed"
    CODE_CLOSED = "code_closed"
    CODE_INVALID = "code_invalid"
    CODE_REQUIRED = "code_required"
    CONFLICT = "conflict"
    CURSOR_INVALID = "cursor_invalid"
    DOCUMENT_MISMATCH = "document_mismatch"
    DOCUMENT_NOT_CONVERTIBLE = "document_not_convertible"
    DOCUMENT_UNAVAILABLE = "document_unavailable"
    DOCUMENT_URL_REFUSED = "document_url_refused"
    ENVELOPE_CLOSED = "envelope_closed"
    ENVELOPE_EXPIRED = "envelope_expired"
    ENVELOPE_PAYMENT_REQUIRED = "envelope_payment_required"
    FIELD_ENTRY_INVALID = "field_entry_invalid"
    FIELD_VALUE_REQUIRED = "field_value_required"
    FORBIDDEN = "forbidden"
    HAND_OVER_REQUIRED = "hand_over_required"
    IDEMPOTENCY_KEY_IN_USE = "idempotency_key_in_use"
    IDEMPOTENCY_KEY_MISSING = "idempotency_key_missing"
    IDEMPOTENCY_KEY_REUSED = "idempotency_key_reused"
    INTERNAL = "internal"
    INVALID_REQUEST = "invalid_request"
    LINK_INVALID = "link_invalid"
    LINK_USED = "link_used"
    MARK_INVALID = "mark_invalid"
    NOT_FOUND = "not_found"
    NOT_YOUR_TURN = "not_your_turn"
    ORG_CHANGED = "org_changed"
    ORIGIN_REFUSED = "origin_refused"
    PARAMETER_UNKNOWN = "parameter_unknown"
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"
    REQUEST_TIMEOUT = "request_timeout"
    SERVICE_UNAVAILABLE = "service_unavailable"
    SIGNATURE_REQUIRED = "signature_required"
    SIGNING_LIMIT_REQUIRED = "signing_limit_required"
    SIGN_IN_UNAVAILABLE = "sign_in_unavailable"
    UNAUTHORIZED = "unauthorized"
    VERSION_INVALID = "version_invalid"
    WEBHOOK_URL_REFUSED = "webhook_url_refused"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        if not isinstance(value, str):
            return None
        unknown = str.__new__(cls, value)
        unknown._name_ = "UNKNOWN"
        unknown._value_ = value
        return unknown
