from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.signing_request_envelope_status import SigningRequestEnvelopeStatus

T = TypeVar("T", bound="SigningRequestEnvelope")


@_attrs_define
class SigningRequestEnvelope:
    """
    Attributes:
        id (str):
        title (str):
        status (SigningRequestEnvelopeStatus):
        expires_at (datetime.datetime):
    """

    id: str
    title: str
    status: SigningRequestEnvelopeStatus
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "status": status,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        title = _checks.string(d.pop("title"))

        status = SigningRequestEnvelopeStatus(d.pop("status"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        signing_request_envelope = cls(
            id=id,
            title=title,
            status=status,
            expires_at=expires_at,
        )

        return signing_request_envelope
