from enum import StrEnum
from typing import Self


class RecipientHandedOffEventDataSealFailureType0Code(StrEnum):
    CREDENTIAL_UNCONFIGURED = "credential_unconfigured"
    DOCUMENT_ALTERED = "document_altered"
    DOCUMENT_MISSING = "document_missing"
    DOCUMENT_UNREADABLE = "document_unreadable"
    FIELDS_MISMATCH = "fields_mismatch"
    FINAL_DOCUMENT_INVALID = "final_document_invalid"
    LEDGER_UNVERIFIED = "ledger_unverified"
    SIGNATURE_INVALID = "signature_invalid"
    SIGNATURE_TOO_LARGE = "signature_too_large"
    SIGNER_CERTIFICATE_INVALID = "signer_certificate_invalid"
    SIGNER_UNAVAILABLE = "signer_unavailable"
    STORAGE_UNAVAILABLE = "storage_unavailable"
    TIMESTAMP_INVALID = "timestamp_invalid"
    TIMESTAMP_MISSING = "timestamp_missing"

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
