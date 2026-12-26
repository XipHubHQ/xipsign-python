from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.webhook_event_api_version import WebhookEventApiVersion
from ..models.webhook_event_type import WebhookEventType

if TYPE_CHECKING:
    from ..models.webhook_event_data import WebhookEventData


T = TypeVar("T", bound="WebhookEvent")


@_attrs_define
class WebhookEvent:
    """
    Attributes:
        id (str):
        type_ (WebhookEventType):
        api_version (WebhookEventApiVersion):
        created_at (datetime.datetime):
        data (WebhookEventData):
    """

    id: str
    type_: WebhookEventType
    api_version: WebhookEventApiVersion
    created_at: datetime.datetime
    data: WebhookEventData

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        api_version = self.api_version.value

        created_at = self.created_at.isoformat()

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "api_version": api_version,
                "created_at": created_at,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.webhook_event_data import WebhookEventData

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        type_ = WebhookEventType(d.pop("type"))

        api_version = WebhookEventApiVersion(d.pop("api_version"))

        created_at = _checks.date_time(d.pop("created_at"))

        data = WebhookEventData.from_dict(d.pop("data"))

        webhook_event = cls(
            id=id,
            type_=type_,
            api_version=api_version,
            created_at=created_at,
            data=data,
        )

        return webhook_event

    @property
    def recipient_id(self) -> str | None:
        """
        The id of the recipient whose turn the event tells of, one of its envelope's
        recipients, or None where it tells of none, as an envelope's event does. At
        `recipient.handed_off` it is the one who handed their turn on, whose
        `handed_off_to` names who has it now.
        """
        recipient = self.data.additional_properties.get("recipient_id")
        return recipient if isinstance(recipient, str) else None
