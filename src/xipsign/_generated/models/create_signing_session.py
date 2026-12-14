from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="CreateSigningSession")


@_attrs_define
class CreateSigningSession:
    """
    Attributes:
        recipient_id (str):
        origin (str):
    """

    recipient_id: str
    origin: str

    def to_dict(self) -> dict[str, Any]:
        recipient_id = self.recipient_id

        origin = self.origin

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipient_id": recipient_id,
                "origin": origin,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        recipient_id = _checks.string(d.pop("recipient_id"))

        origin = _checks.string(d.pop("origin"))

        create_signing_session = cls(
            recipient_id=recipient_id,
            origin=origin,
        )

        return create_signing_session
