from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="ConvertDocument")


@_attrs_define
class ConvertDocument:
    """
    Attributes:
        name (str):
        content_base64 (str):
    """

    name: str
    content_base64: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        content_base64 = self.content_base64

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "content_base64": content_base64,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        content_base64 = _checks.string(d.pop("content_base64"))

        convert_document = cls(
            name=name,
            content_base64=content_base64,
        )

        return convert_document
