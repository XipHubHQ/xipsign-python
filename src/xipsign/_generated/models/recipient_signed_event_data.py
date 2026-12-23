from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.recipient_signed_event_data_routing import RecipientSignedEventDataRouting
from ..models.recipient_signed_event_data_status import RecipientSignedEventDataStatus

if TYPE_CHECKING:
    from ..models.recipient_signed_event_data_documents_item import (
        RecipientSignedEventDataDocumentsItem,
    )
    from ..models.recipient_signed_event_data_recipients_item import (
        RecipientSignedEventDataRecipientsItem,
    )
    from ..models.recipient_signed_event_data_seal_failure_type_0 import (
        RecipientSignedEventDataSealFailureType0,
    )
    from ..models.recipient_signed_event_data_sealed_copy_type_0 import (
        RecipientSignedEventDataSealedCopyType0,
    )


T = TypeVar("T", bound="RecipientSignedEventData")


@_attrs_define
class RecipientSignedEventData:
    """
    Attributes:
        id (str):
        title (str):
        status (RecipientSignedEventDataStatus):
        seal_failure (None | RecipientSignedEventDataSealFailureType0):
        sealed_copy (None | RecipientSignedEventDataSealedCopyType0):
        routing (RecipientSignedEventDataRouting):
        created_at (datetime.datetime):
        expires_at (datetime.datetime):
        documents (list[RecipientSignedEventDataDocumentsItem]):
        recipients (list[RecipientSignedEventDataRecipientsItem]):
        recipient_id (str):
    """

    id: str
    title: str
    status: RecipientSignedEventDataStatus
    seal_failure: None | RecipientSignedEventDataSealFailureType0
    sealed_copy: None | RecipientSignedEventDataSealedCopyType0
    routing: RecipientSignedEventDataRouting
    created_at: datetime.datetime
    expires_at: datetime.datetime
    documents: list[RecipientSignedEventDataDocumentsItem]
    recipients: list[RecipientSignedEventDataRecipientsItem]
    recipient_id: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.recipient_signed_event_data_seal_failure_type_0 import (
            RecipientSignedEventDataSealFailureType0,
        )
        from ..models.recipient_signed_event_data_sealed_copy_type_0 import (
            RecipientSignedEventDataSealedCopyType0,
        )

        id = self.id

        title = self.title

        status = self.status.value

        seal_failure: dict[str, Any] | None
        if isinstance(self.seal_failure, RecipientSignedEventDataSealFailureType0):
            seal_failure = self.seal_failure.to_dict()
        else:
            seal_failure = self.seal_failure

        sealed_copy: dict[str, Any] | None
        if isinstance(self.sealed_copy, RecipientSignedEventDataSealedCopyType0):
            sealed_copy = self.sealed_copy.to_dict()
        else:
            sealed_copy = self.sealed_copy

        routing = self.routing.value

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        recipient_id = self.recipient_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "status": status,
                "seal_failure": seal_failure,
                "sealed_copy": sealed_copy,
                "routing": routing,
                "created_at": created_at,
                "expires_at": expires_at,
                "documents": documents,
                "recipients": recipients,
                "recipient_id": recipient_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recipient_signed_event_data_documents_item import (
            RecipientSignedEventDataDocumentsItem,
        )
        from ..models.recipient_signed_event_data_recipients_item import (
            RecipientSignedEventDataRecipientsItem,
        )
        from ..models.recipient_signed_event_data_seal_failure_type_0 import (
            RecipientSignedEventDataSealFailureType0,
        )
        from ..models.recipient_signed_event_data_sealed_copy_type_0 import (
            RecipientSignedEventDataSealedCopyType0,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        title = _checks.string(d.pop("title"))

        status = RecipientSignedEventDataStatus(d.pop("status"))

        def _parse_seal_failure(
            data: object,
        ) -> None | RecipientSignedEventDataSealFailureType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seal_failure_type_0 = (
                    RecipientSignedEventDataSealFailureType0.from_dict(data)
                )

                return seal_failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            seal_failure_type_1 = _checks.null(data)

            return seal_failure_type_1

        seal_failure = _parse_seal_failure(d.pop("seal_failure"))

        def _parse_sealed_copy(
            data: object,
        ) -> None | RecipientSignedEventDataSealedCopyType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sealed_copy_type_0 = RecipientSignedEventDataSealedCopyType0.from_dict(
                    data
                )

                return sealed_copy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            sealed_copy_type_1 = _checks.null(data)

            return sealed_copy_type_1

        sealed_copy = _parse_sealed_copy(d.pop("sealed_copy"))

        routing = RecipientSignedEventDataRouting(d.pop("routing"))

        created_at = _checks.date_time(d.pop("created_at"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        documents = []
        _documents = _checks.array(d.pop("documents"))
        for documents_item_data in _documents:
            documents_item = RecipientSignedEventDataDocumentsItem.from_dict(
                documents_item_data
            )

            documents.append(documents_item)

        recipients = []
        _recipients = _checks.array(d.pop("recipients"))
        for recipients_item_data in _recipients:
            recipients_item = RecipientSignedEventDataRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

        recipient_id = _checks.string(d.pop("recipient_id"))

        recipient_signed_event_data = cls(
            id=id,
            title=title,
            status=status,
            seal_failure=seal_failure,
            sealed_copy=sealed_copy,
            routing=routing,
            created_at=created_at,
            expires_at=expires_at,
            documents=documents,
            recipients=recipients,
            recipient_id=recipient_id,
        )

        return recipient_signed_event_data
