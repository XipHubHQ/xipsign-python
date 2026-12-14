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

T = TypeVar("T", bound="CreateEnvelopeFieldsItemType0")


@_attrs_define
class CreateEnvelopeFieldsItemType0:
    """
    Attributes:
        kind (Literal['signature']):
        recipient (int):
        document (int):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
    """

    kind: Literal["signature"]
    recipient: int
    document: int
    page: int
    x: int
    y: int
    width: int
    height: int

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        recipient = self.recipient

        document = self.document

        page = self.page

        x = self.x

        y = self.y

        width = self.width

        height = self.height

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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["signature"], d.pop("kind"))
        if kind != "signature":
            raise ValueError(f"kind must match const 'signature', got '{kind}'")

        recipient = _checks.integer(d.pop("recipient"))

        document = _checks.integer(d.pop("document"))

        page = _checks.integer(d.pop("page"))

        x = _checks.integer(d.pop("x"))

        y = _checks.integer(d.pop("y"))

        width = _checks.integer(d.pop("width"))

        height = _checks.integer(d.pop("height"))

        create_envelope_fields_item_type_0 = cls(
            kind=kind,
            recipient=recipient,
            document=document,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
        )

        return create_envelope_fields_item_type_0
