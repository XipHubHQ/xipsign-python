from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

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

    def to_dict(self) -> dict[str, Any]:
        sender_email = self.sender_email

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        field_dict: dict[str, Any] = {}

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

        return create_draft
