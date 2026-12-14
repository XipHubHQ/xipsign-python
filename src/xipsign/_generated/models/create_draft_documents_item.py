from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="CreateDraftDocumentsItem")


@_attrs_define
class CreateDraftDocumentsItem:
    """
    Attributes:
        name (str):
        url (str):
        sha256 (str):
        origin (str):
    """

    name: str
    url: str
    sha256: str
    origin: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        url = self.url

        sha256 = self.sha256

        origin = self.origin

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "url": url,
                "sha256": sha256,
                "origin": origin,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        url = _checks.string(d.pop("url"))

        sha256 = _checks.string(d.pop("sha256"))

        origin = _checks.string(d.pop("origin"))

        create_draft_documents_item = cls(
            name=name,
            url=url,
            sha256=sha256,
            origin=origin,
        )

        return create_draft_documents_item
