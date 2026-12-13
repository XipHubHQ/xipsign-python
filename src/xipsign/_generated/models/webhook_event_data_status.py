from enum import StrEnum


class WebhookEventDataStatus(StrEnum):
    COMPLETED = "completed"
    DECLINED = "declined"
    EXPIRED = "expired"
    SENT = "sent"
    SIGNED = "signed"
    VOIDED = "voided"

    def __str__(self) -> str:
        return str(self.value)
