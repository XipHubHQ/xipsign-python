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

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        content_type = self.content_type

        content_base64 = self.content_base64

        field_dict: dict[str, Any] = {}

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

        return create_envelope_documents_item
