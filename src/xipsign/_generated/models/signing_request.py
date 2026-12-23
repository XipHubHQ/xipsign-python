from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

if TYPE_CHECKING:
    from ..models.signing_request_documents_item import SigningRequestDocumentsItem
    from ..models.signing_request_envelope import SigningRequestEnvelope
    from ..models.signing_request_fields_item import SigningRequestFieldsItem
    from ..models.signing_request_filled_item import SigningRequestFilledItem
    from ..models.signing_request_recipient import SigningRequestRecipient
    from ..models.signing_request_sender import SigningRequestSender


T = TypeVar("T", bound="SigningRequest")


@_attrs_define
class SigningRequest:
    """
    Attributes:
        envelope (SigningRequestEnvelope):
        sender (SigningRequestSender):
        recipient (SigningRequestRecipient):
        fields (list[SigningRequestFieldsItem]):
        documents (list[SigningRequestDocumentsItem]):
        filled (list[SigningRequestFilledItem]):
    """

    envelope: SigningRequestEnvelope
    sender: SigningRequestSender
    recipient: SigningRequestRecipient
    fields: list[SigningRequestFieldsItem]
    documents: list[SigningRequestDocumentsItem]
    filled: list[SigningRequestFilledItem]

    def to_dict(self) -> dict[str, Any]:
        envelope = self.envelope.to_dict()

        sender = self.sender.to_dict()

        recipient = self.recipient.to_dict()

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        filled = []
        for filled_item_data in self.filled:
            filled_item = filled_item_data.to_dict()
            filled.append(filled_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "envelope": envelope,
                "sender": sender,
                "recipient": recipient,
                "fields": fields,
                "documents": documents,
                "filled": filled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_documents_item import SigningRequestDocumentsItem
        from ..models.signing_request_envelope import SigningRequestEnvelope
        from ..models.signing_request_fields_item import SigningRequestFieldsItem
        from ..models.signing_request_filled_item import SigningRequestFilledItem
        from ..models.signing_request_recipient import SigningRequestRecipient
        from ..models.signing_request_sender import SigningRequestSender

        d = dict(_checks.mapping(src_dict))
        envelope = SigningRequestEnvelope.from_dict(d.pop("envelope"))

        sender = SigningRequestSender.from_dict(d.pop("sender"))

        recipient = SigningRequestRecipient.from_dict(d.pop("recipient"))

        fields = []
        _fields = _checks.array(d.pop("fields"))
        for fields_item_data in _fields:
            fields_item = SigningRequestFieldsItem.from_dict(fields_item_data)

            fields.append(fields_item)

        documents = []
        _documents = _checks.array(d.pop("documents"))
        for documents_item_data in _documents:
            documents_item = SigningRequestDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        filled = []
        _filled = _checks.array(d.pop("filled"))
        for filled_item_data in _filled:
            filled_item = SigningRequestFilledItem.from_dict(filled_item_data)

            filled.append(filled_item)

        signing_request = cls(
            envelope=envelope,
            sender=sender,
            recipient=recipient,
            fields=fields,
            documents=documents,
            filled=filled,
        )

        return signing_request
