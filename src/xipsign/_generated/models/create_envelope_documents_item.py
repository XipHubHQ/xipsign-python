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

from ... import _checks

T = TypeVar("T", bound="CreateEnvelopeDocumentsItem")


@_attrs_define
class CreateEnvelopeDocumentsItem:
    """
    Attributes:
        name (str):
        content_type (Literal['application/pdf']):
        content_base64 (str):
    """

    name: str
    content_type: Literal["application/pdf"]
    content_base64: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        content_type = self.content_type

        content_base64 = self.content_base64

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "content_type": content_type,
                "content_base64": content_base64,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        content_type = cast(Literal["application/pdf"], d.pop("content_type"))
        if content_type != "application/pdf":
            raise ValueError(
                f"content_type must match const 'application/pdf', got '{content_type}'"
            )

        content_base64 = _checks.string(d.pop("content_base64"))

        create_envelope_documents_item = cls(
            name=name,
            content_type=content_type,
            content_base64=content_base64,
        )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional = prop_dict

            additional_properties[prop_name] = additional

        create_envelope_documents_item.additional_properties = additional_properties
        return create_envelope_documents_item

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
