from enum import StrEnum


class ConvertDocumentXipVersion(StrEnum):
    VALUE_0 = "2026-09-26"

    def __str__(self) -> str:
        return str(self.value)
