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
    from ..models.create_envelope_fields_item_type_6_shown_when import (
        CreateEnvelopeFieldsItemType6ShownWhen,
    )


T = TypeVar("T", bound="CreateEnvelopeFieldsItemType6")


@_attrs_define
class CreateEnvelopeFieldsItemType6:
    """
    Attributes:
        kind (Literal['attachment']):
        recipient (int):
        document (int):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
        shown_when (CreateEnvelopeFieldsItemType6ShownWhen | Unset):
        label (str | Unset):
    """

    kind: Literal["attachment"]
    recipient: int
    document: int
    page: int
    x: int
    y: int
    width: int
    height: int
    shown_when: CreateEnvelopeFieldsItemType6ShownWhen | Unset = UNSET
    label: str | Unset = UNSET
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

        label = self.label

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
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_envelope_fields_item_type_6_shown_when import (
            CreateEnvelopeFieldsItemType6ShownWhen,
        )

        d = dict(src_dict)
        kind = cast(Literal["attachment"], d.pop("kind"))
        if kind != "attachment":
            raise ValueError(f"kind must match const 'attachment', got '{kind}'")

        recipient = d.pop("recipient")

        document = d.pop("document")

        page = d.pop("page")

        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        _shown_when = d.pop("shown_when", UNSET)
        shown_when: CreateEnvelopeFieldsItemType6ShownWhen | Unset
        if isinstance(_shown_when, Unset):
            shown_when = UNSET
        else:
            shown_when = CreateEnvelopeFieldsItemType6ShownWhen.from_dict(_shown_when)

        label = d.pop("label", UNSET)

        create_envelope_fields_item_type_6 = cls(
            kind=kind,
            recipient=recipient,
            document=document,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
            shown_when=shown_when,
            label=label,
        )

        create_envelope_fields_item_type_6.additional_properties = d
        return create_envelope_fields_item_type_6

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
