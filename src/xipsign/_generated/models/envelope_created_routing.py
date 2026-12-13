from enum import StrEnum


class EnvelopeCreatedRouting(StrEnum):
    AT_ONCE = "at_once"
    IN_ORDER = "in_order"

    def __str__(self) -> str:
        return str(self.value)
