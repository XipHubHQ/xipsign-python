from enum import StrEnum


class WebhookEventDataRecipientsItemRole(StrEnum):
    COPY = "copy"
    SIGNER = "signer"

    def __str__(self) -> str:
        return str(self.value)
