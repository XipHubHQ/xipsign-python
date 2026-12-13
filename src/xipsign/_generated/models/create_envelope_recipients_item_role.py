from enum import StrEnum


class CreateEnvelopeRecipientsItemRole(StrEnum):
    COPY = "copy"
    SIGNER = "signer"

    def __str__(self) -> str:
        return str(self.value)
