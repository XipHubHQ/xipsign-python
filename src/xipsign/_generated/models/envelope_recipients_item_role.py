from enum import StrEnum


class EnvelopeRecipientsItemRole(StrEnum):
    COPY = "copy"
    SIGNER = "signer"

    def __str__(self) -> str:
        return str(self.value)
