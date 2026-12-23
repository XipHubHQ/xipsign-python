from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.recipient_approved_event_data_seal_failure_type_0_code import (
    RecipientApprovedEventDataSealFailureType0Code,
)

T = TypeVar("T", bound="RecipientApprovedEventDataSealFailureType0")


@_attrs_define
class RecipientApprovedEventDataSealFailureType0:
    """
    Attributes:
        code (RecipientApprovedEventDataSealFailureType0Code):
        failed_at (datetime.datetime):
    """

    code: RecipientApprovedEventDataSealFailureType0Code
    failed_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        failed_at = self.failed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "failed_at": failed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        code = RecipientApprovedEventDataSealFailureType0Code(d.pop("code"))

        failed_at = _checks.date_time(d.pop("failed_at"))

        recipient_approved_event_data_seal_failure_type_0 = cls(
            code=code,
            failed_at=failed_at,
        )

        return recipient_approved_event_data_seal_failure_type_0
