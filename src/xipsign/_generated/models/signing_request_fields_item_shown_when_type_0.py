from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="SigningRequestFieldsItemShownWhenType0")


@_attrs_define
class SigningRequestFieldsItemShownWhenType0:
    """
    Attributes:
        field_id (str):
        checked (bool):
    """

    field_id: str
    checked: bool

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        checked = self.checked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field_id": field_id,
                "checked": checked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        field_id = _checks.string(d.pop("field_id"))

        checked = _checks.boolean(d.pop("checked"))

        signing_request_fields_item_shown_when_type_0 = cls(
            field_id=field_id,
            checked=checked,
        )

        return signing_request_fields_item_shown_when_type_0
