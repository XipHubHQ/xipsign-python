from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.signed_envelope_status import SignedEnvelopeStatus
from ..models.signed_recipient_status import SignedRecipientStatus

T = TypeVar("T", bound="Signed")


@_attrs_define
class Signed:
    """
    Attributes:
        recipient_status (SignedRecipientStatus):
        envelope_status (SignedEnvelopeStatus):
        signed_at (datetime.datetime):
    """

    recipient_status: SignedRecipientStatus
    envelope_status: SignedEnvelopeStatus
    signed_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        recipient_status = self.recipient_status.value

        envelope_status = self.envelope_status.value

        signed_at = self.signed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipient_status": recipient_status,
                "envelope_status": envelope_status,
                "signed_at": signed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        recipient_status = SignedRecipientStatus(d.pop("recipient_status"))

        envelope_status = SignedEnvelopeStatus(d.pop("envelope_status"))

        signed_at = _checks.date_time(d.pop("signed_at"))

        signed = cls(
            recipient_status=recipient_status,
            envelope_status=envelope_status,
            signed_at=signed_at,
        )

        return signed
