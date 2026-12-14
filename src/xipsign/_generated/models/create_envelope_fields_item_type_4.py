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
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateEnvelopeFieldsItemType4")


@_attrs_define
class CreateEnvelopeFieldsItemType4:
    """
    Attributes:
        kind (Literal['text']):
        recipient (int):
        document (int):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
        value (str | Unset):
    """

    kind: Literal["text"]
    recipient: int
    document: int
    page: int
    x: int
    y: int
    width: int
    height: int
    value: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        recipient = self.recipient

        document = self.document

        page = self.page

        x = self.x

        y = self.y

        width = self.width

        height = self.height

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "recipient": recipient,
                "document": document,
                "page": page,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["text"], d.pop("kind"))
        if kind != "text":
            raise ValueError(f"kind must match const 'text', got '{kind}'")

        recipient = _checks.integer(d.pop("recipient"))

        document = _checks.integer(d.pop("document"))

        page = _checks.integer(d.pop("page"))

        x = _checks.integer(d.pop("x"))

        y = _checks.integer(d.pop("y"))

        width = _checks.integer(d.pop("width"))

        height = _checks.integer(d.pop("height"))

        _value = d.pop("value", UNSET)
        value: str | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = _checks.string(_value)

        create_envelope_fields_item_type_4 = cls(
            kind=kind,
            recipient=recipient,
            document=document,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
            value=value,
        )

        return create_envelope_fields_item_type_4
