from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks

if TYPE_CHECKING:
    from ..models.create_draft_documents_item import CreateDraftDocumentsItem


T = TypeVar("T", bound="CreateDraft")


@_attrs_define
class CreateDraft:
    """
    Attributes:
        sender_email (str):
        documents (list[CreateDraftDocumentsItem]):
    """

    sender_email: str
    documents: list[CreateDraftDocumentsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sender_email = self.sender_email

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sender_email": sender_email,
                "documents": documents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_draft_documents_item import CreateDraftDocumentsItem

        d = dict(_checks.mapping(src_dict))
        sender_email = _checks.string(d.pop("sender_email"))

        documents = []
        _documents = _checks.array(d.pop("documents"))
        for documents_item_data in _documents:
            documents_item = CreateDraftDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        create_draft = cls(
            sender_email=sender_email,
            documents=documents,
        )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional = prop_dict

            additional_properties[prop_name] = additional

        create_draft.additional_properties = additional_properties
        return create_draft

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
