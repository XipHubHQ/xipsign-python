from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.envelope_created_routing import EnvelopeCreatedRouting
from ..models.envelope_created_status import EnvelopeCreatedStatus

if TYPE_CHECKING:
    from ..models.envelope_created_documents_item import EnvelopeCreatedDocumentsItem
    from ..models.envelope_created_recipients_item import EnvelopeCreatedRecipientsItem


T = TypeVar("T", bound="EnvelopeCreated")


@_attrs_define
class EnvelopeCreated:
    """
    Attributes:
        id (str):
        status (EnvelopeCreatedStatus):
        routing (EnvelopeCreatedRouting):
        expires_at (datetime.datetime):
        documents (list[EnvelopeCreatedDocumentsItem]):
        recipients (list[EnvelopeCreatedRecipientsItem]):
    """

    id: str
    status: EnvelopeCreatedStatus
    routing: EnvelopeCreatedRouting
    expires_at: datetime.datetime
    documents: list[EnvelopeCreatedDocumentsItem]
    recipients: list[EnvelopeCreatedRecipientsItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        routing = self.routing.value

        expires_at = self.expires_at.isoformat()

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "routing": routing,
                "expires_at": expires_at,
                "documents": documents,
                "recipients": recipients,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.envelope_created_documents_item import (
            EnvelopeCreatedDocumentsItem,
        )
        from ..models.envelope_created_recipients_item import (
            EnvelopeCreatedRecipientsItem,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        status = EnvelopeCreatedStatus(d.pop("status"))

        routing = EnvelopeCreatedRouting(d.pop("routing"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        documents = []
        _documents = _checks.array(d.pop("documents"))
        for documents_item_data in _documents:
            documents_item = EnvelopeCreatedDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        recipients = []
        _recipients = _checks.array(d.pop("recipients"))
        for recipients_item_data in _recipients:
            recipients_item = EnvelopeCreatedRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

        envelope_created = cls(
            id=id,
            status=status,
            routing=routing,
            expires_at=expires_at,
            documents=documents,
            recipients=recipients,
        )

        return envelope_created
