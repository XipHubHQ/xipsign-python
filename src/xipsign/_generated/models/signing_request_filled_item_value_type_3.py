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

T = TypeVar("T", bound="SigningRequestFilledItemValueType3")


@_attrs_define
class SigningRequestFilledItemValueType3:
    """
    Attributes:
        kind (Literal['file']):
        name (str):
    """

    kind: Literal["file"]
    name: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["file"], d.pop("kind"))
        if kind != "file":
            raise ValueError(f"kind must match const 'file', got '{kind}'")

        name = _checks.string(d.pop("name"))

        signing_request_filled_item_value_type_3 = cls(
            kind=kind,
            name=name,
        )

        return signing_request_filled_item_value_type_3
