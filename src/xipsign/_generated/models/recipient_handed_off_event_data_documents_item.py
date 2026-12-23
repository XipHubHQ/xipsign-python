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

T = TypeVar("T", bound="RecipientHandedOffEventDataDocumentsItem")


@_attrs_define
class RecipientHandedOffEventDataDocumentsItem:
    """
    Attributes:
        id (str):
        name (str):
        content_type (Literal['application/pdf']):
        size_bytes (int):
        sha256 (str):
    """

    id: str
    name: str
    content_type: Literal["application/pdf"]
    size_bytes: int
    sha256: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        content_type = self.content_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "sha256": sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        name = _checks.string(d.pop("name"))

        content_type = cast(Literal["application/pdf"], d.pop("content_type"))
        if content_type != "application/pdf":
            raise ValueError(
                f"content_type must match const 'application/pdf', got '{content_type}'"
            )

        size_bytes = _checks.integer(d.pop("size_bytes"))

        sha256 = _checks.string(d.pop("sha256"))

        recipient_handed_off_event_data_documents_item = cls(
            id=id,
            name=name,
            content_type=content_type,
            size_bytes=size_bytes,
            sha256=sha256,
        )

        return recipient_handed_off_event_data_documents_item
