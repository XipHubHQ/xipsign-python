from enum import StrEnum
from typing import Self


class WebhookCreatedEventsItem(StrEnum):
    ENVELOPE_COMPLETED = "envelope.completed"
    ENVELOPE_DECLINED = "envelope.declined"
    ENVELOPE_EXPIRED = "envelope.expired"
    ENVELOPE_VOIDED = "envelope.voided"
    RECIPIENT_APPROVED = "recipient.approved"
    RECIPIENT_HANDED_OFF = "recipient.handed_off"
    RECIPIENT_SIGNED = "recipient.signed"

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
