from enum import StrEnum


class WebhookEventType(StrEnum):
    ENVELOPE_COMPLETED = "envelope.completed"
    ENVELOPE_DECLINED = "envelope.declined"
    ENVELOPE_EXPIRED = "envelope.expired"
    ENVELOPE_VOIDED = "envelope.voided"

    def __str__(self) -> str:
        return str(self.value)
