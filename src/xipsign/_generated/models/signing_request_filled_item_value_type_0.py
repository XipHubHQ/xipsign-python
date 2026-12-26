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

T = TypeVar("T", bound="SigningRequestFilledItemValueType0")


@_attrs_define
class SigningRequestFilledItemValueType0:
    """
    Attributes:
        kind (Literal['text']):
        text (str):
    """

    kind: Literal["text"]
    text: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["text"], d.pop("kind"))
        if kind != "text":
            raise ValueError(f"kind must match const 'text', got '{kind}'")

        text = _checks.string(d.pop("text"))

        signing_request_filled_item_value_type_0 = cls(
            kind=kind,
            text=text,
        )

        return signing_request_filled_item_value_type_0
