from enum import StrEnum


class EnvelopeRecipientsItemStatus(StrEnum):
    ADOPTED = "adopted"
    DECLINED = "declined"
    OPENED = "opened"
    PENDING = "pending"
    SIGNED = "signed"

    def __str__(self) -> str:
        return str(self.value)
