from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="SigningRequestFieldsItemAttachedType0")


@_attrs_define
class SigningRequestFieldsItemAttachedType0:
    """
    Attributes:
        sha256 (str):
        name (str):
        pages (int):
    """

    sha256: str
    name: str
    pages: int

    def to_dict(self) -> dict[str, Any]:
        sha256 = self.sha256

        name = self.name

        pages = self.pages

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sha256": sha256,
                "name": name,
                "pages": pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        sha256 = _checks.string(d.pop("sha256"))

        name = _checks.string(d.pop("name"))

        pages = _checks.integer(d.pop("pages"))

        signing_request_fields_item_attached_type_0 = cls(
            sha256=sha256,
            name=name,
            pages=pages,
        )

        return signing_request_fields_item_attached_type_0
