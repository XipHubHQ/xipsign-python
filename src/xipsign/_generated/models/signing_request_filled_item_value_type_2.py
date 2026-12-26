from __future__ import annotations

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

T = TypeVar("T", bound="SigningRequestFilledItemValueType2")


@_attrs_define
class SigningRequestFilledItemValueType2:
    """
    Attributes:
        kind (Literal['checkbox']):
        checked (bool):
    """

    kind: Literal["checkbox"]
    checked: bool

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        checked = self.checked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "checked": checked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["checkbox"], d.pop("kind"))
        if kind != "checkbox":
            raise ValueError(f"kind must match const 'checkbox', got '{kind}'")

        checked = _checks.boolean(d.pop("checked"))

        signing_request_filled_item_value_type_2 = cls(
            kind=kind,
            checked=checked,
        )

        return signing_request_filled_item_value_type_2
