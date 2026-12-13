from enum import StrEnum


class EnvelopeStatus(StrEnum):
    COMPLETED = "completed"
    DECLINED = "declined"
    EXPIRED = "expired"
    SENT = "sent"
    SIGNED = "signed"
    VOIDED = "voided"

    def __str__(self) -> str:
        return str(self.value)
