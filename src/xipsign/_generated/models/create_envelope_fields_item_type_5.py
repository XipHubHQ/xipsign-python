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
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateEnvelopeFieldsItemType5")


@_attrs_define
class CreateEnvelopeFieldsItemType5:
    """
    Attributes:
        kind (Literal['checkbox']):
        recipient (int):
        document (int):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
        value (bool | Unset):
    """

    kind: Literal["checkbox"]
    recipient: int
    document: int
    page: int
    x: int
    y: int
    width: int
    height: int
    value: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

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
        field_dict.update(self.additional_properties)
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
        d = dict(src_dict)
        kind = cast(Literal["checkbox"], d.pop("kind"))
        if kind != "checkbox":
            raise ValueError(f"kind must match const 'checkbox', got '{kind}'")

        recipient = d.pop("recipient")

        document = d.pop("document")

        page = d.pop("page")

        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        value = d.pop("value", UNSET)

        create_envelope_fields_item_type_5 = cls(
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

        create_envelope_fields_item_type_5.additional_properties = d
        return create_envelope_fields_item_type_5

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
