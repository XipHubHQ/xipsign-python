from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    Self,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="EnvelopeVoided")


@_attrs_define
class EnvelopeVoided:
    """
    Attributes:
        id (str):
        status (Literal['voided']):
        voided_at (datetime.datetime):
    """

    id: str
    status: Literal["voided"]
    voided_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status

        voided_at = self.voided_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "voided_at": voided_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        status = cast(Literal["voided"], d.pop("status"))
        if status != "voided":
            raise ValueError(f"status must match const 'voided', got '{status}'")

        voided_at = datetime.datetime.fromisoformat(d.pop("voided_at"))

        envelope_voided = cls(
            id=id,
            status=status,
            voided_at=voided_at,
        )

        return envelope_voided
