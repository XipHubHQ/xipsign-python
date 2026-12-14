from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        url = self.url

        sha256 = self.sha256

        origin = self.origin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional = prop_dict

            additional_properties[prop_name] = additional

        create_draft_documents_item.additional_properties = additional_properties
        return create_draft_documents_item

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
