from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="RecipientHandedOffEventDataSealedCopyType0")


@_attrs_define
class RecipientHandedOffEventDataSealedCopyType0:
    """
    Attributes:
        size_bytes (int):
        sha256 (str):
        sealed_at (datetime.datetime):
    """

    size_bytes: int
    sha256: str
    sealed_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        size_bytes = self.size_bytes

        sha256 = self.sha256

        sealed_at = self.sealed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "size_bytes": size_bytes,
                "sha256": sha256,
                "sealed_at": sealed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        size_bytes = _checks.integer(d.pop("size_bytes"))

        sha256 = _checks.string(d.pop("sha256"))

        sealed_at = _checks.date_time(d.pop("sealed_at"))

        recipient_handed_off_event_data_sealed_copy_type_0 = cls(
            size_bytes=size_bytes,
            sha256=sha256,
            sealed_at=sealed_at,
        )

        return recipient_handed_off_event_data_sealed_copy_type_0
