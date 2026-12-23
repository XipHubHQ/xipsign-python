from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..models.webhook_event_data_routing import WebhookEventDataRouting
from ..models.webhook_event_data_status import WebhookEventDataStatus

if TYPE_CHECKING:
    from ..models.webhook_event_data_documents_item import WebhookEventDataDocumentsItem
    from ..models.webhook_event_data_recipients_item import (
        WebhookEventDataRecipientsItem,
    )
    from ..models.webhook_event_data_seal_failure_type_0 import (
        WebhookEventDataSealFailureType0,
    )
    from ..models.webhook_event_data_sealed_copy_type_0 import (
        WebhookEventDataSealedCopyType0,
    )


T = TypeVar("T", bound="WebhookEventData")


@_attrs_define
class WebhookEventData:
    """
    Attributes:
        id (str):
        title (str):
        status (WebhookEventDataStatus):
        seal_failure (None | WebhookEventDataSealFailureType0):
        sealed_copy (None | WebhookEventDataSealedCopyType0):
        routing (WebhookEventDataRouting):
        created_at (datetime.datetime):
        expires_at (datetime.datetime):
        documents (list[WebhookEventDataDocumentsItem]):
        recipients (list[WebhookEventDataRecipientsItem]):
    """

    id: str
    title: str
    status: WebhookEventDataStatus
    seal_failure: None | WebhookEventDataSealFailureType0
    sealed_copy: None | WebhookEventDataSealedCopyType0
    routing: WebhookEventDataRouting
    created_at: datetime.datetime
    expires_at: datetime.datetime
    documents: list[WebhookEventDataDocumentsItem]
    recipients: list[WebhookEventDataRecipientsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_event_data_seal_failure_type_0 import (
            WebhookEventDataSealFailureType0,
        )
        from ..models.webhook_event_data_sealed_copy_type_0 import (
            WebhookEventDataSealedCopyType0,
        )

        id = self.id

        title = self.title

        status = self.status.value

        seal_failure: dict[str, Any] | None
        if isinstance(self.seal_failure, WebhookEventDataSealFailureType0):
            seal_failure = self.seal_failure.to_dict()
        else:
            seal_failure = self.seal_failure

        sealed_copy: dict[str, Any] | None
        if isinstance(self.sealed_copy, WebhookEventDataSealedCopyType0):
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.webhook_event_data_documents_item import (
            WebhookEventDataDocumentsItem,
        )
        from ..models.webhook_event_data_recipients_item import (
            WebhookEventDataRecipientsItem,
        )
        from ..models.webhook_event_data_seal_failure_type_0 import (
            WebhookEventDataSealFailureType0,
        )
        from ..models.webhook_event_data_sealed_copy_type_0 import (
            WebhookEventDataSealedCopyType0,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        title = _checks.string(d.pop("title"))

        status = WebhookEventDataStatus(d.pop("status"))

        def _parse_seal_failure(
            data: object,
        ) -> None | WebhookEventDataSealFailureType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seal_failure_type_0 = WebhookEventDataSealFailureType0.from_dict(data)

                return seal_failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            seal_failure_type_1 = _checks.null(data)

            return seal_failure_type_1

        seal_failure = _parse_seal_failure(d.pop("seal_failure"))

        def _parse_sealed_copy(data: object) -> None | WebhookEventDataSealedCopyType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sealed_copy_type_0 = WebhookEventDataSealedCopyType0.from_dict(data)

                return sealed_copy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            sealed_copy_type_1 = _checks.null(data)

            return sealed_copy_type_1

        sealed_copy = _parse_sealed_copy(d.pop("sealed_copy"))

        routing = WebhookEventDataRouting(d.pop("routing"))

        created_at = _checks.date_time(d.pop("created_at"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        documents = []
        _documents = _checks.array(d.pop("documents"))
        for documents_item_data in _documents:
            documents_item = WebhookEventDataDocumentsItem.from_dict(
                documents_item_data
            )

            documents.append(documents_item)

        recipients = []
        _recipients = _checks.array(d.pop("recipients"))
        for recipients_item_data in _recipients:
            recipients_item = WebhookEventDataRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

        webhook_event_data = cls(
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
        )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional = prop_dict

            additional_properties[prop_name] = additional

        webhook_event_data.additional_properties = additional_properties
        return webhook_event_data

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
