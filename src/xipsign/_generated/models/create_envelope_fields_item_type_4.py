from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    Self,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_envelope_fields_item_type_4_shown_when import (
        CreateEnvelopeFieldsItemType4ShownWhen,
    )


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
        shown_when (CreateEnvelopeFieldsItemType4ShownWhen | Unset):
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
    shown_when: CreateEnvelopeFieldsItemType4ShownWhen | Unset = UNSET
    value: str | Unset = UNSET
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

        shown_when: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shown_when, Unset):
            shown_when = self.shown_when.to_dict()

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
        if shown_when is not UNSET:
            field_dict["shown_when"] = shown_when
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_envelope_fields_item_type_4_shown_when import (
            CreateEnvelopeFieldsItemType4ShownWhen,
        )

        d = dict(src_dict)
        kind = cast(Literal["text"], d.pop("kind"))
        if kind != "text":
            raise ValueError(f"kind must match const 'text', got '{kind}'")

        recipient = d.pop("recipient")

        document = d.pop("document")

        page = d.pop("page")

        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        _shown_when = d.pop("shown_when", UNSET)
        shown_when: CreateEnvelopeFieldsItemType4ShownWhen | Unset
        if isinstance(_shown_when, Unset):
            shown_when = UNSET
        else:
            shown_when = CreateEnvelopeFieldsItemType4ShownWhen.from_dict(_shown_when)

        value = d.pop("value", UNSET)

        create_envelope_fields_item_type_4 = cls(
            kind=kind,
            recipient=recipient,
            document=document,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
            shown_when=shown_when,
            value=value,
        )

        create_envelope_fields_item_type_4.additional_properties = d
        return create_envelope_fields_item_type_4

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
