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

T = TypeVar("T", bound="SigningRequestFilledItemValueType1")


@_attrs_define
class SigningRequestFilledItemValueType1:
    """
    Attributes:
        kind (Literal['day']):
        day (datetime.date):
    """

    kind: Literal["day"]
    day: datetime.date

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        day = self.day.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "day": day,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["day"], d.pop("kind"))
        if kind != "day":
            raise ValueError(f"kind must match const 'day', got '{kind}'")

        day = datetime.date.fromisoformat(d.pop("day"))

        signing_request_filled_item_value_type_1 = cls(
            kind=kind,
            day=day,
        )

        return signing_request_filled_item_value_type_1
