from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.webhook_event_data_recipients_item_role import (
    WebhookEventDataRecipientsItemRole,
)
from ..models.webhook_event_data_recipients_item_status import (
    WebhookEventDataRecipientsItemStatus,
)

T = TypeVar("T", bound="WebhookEventDataRecipientsItem")


@_attrs_define
class WebhookEventDataRecipientsItem:
    """
    Attributes:
        id (str):
        order (int):
        name (str):
        email (str):
        role (WebhookEventDataRecipientsItemRole):
        status (WebhookEventDataRecipientsItemStatus):
        signed_at (datetime.datetime | None):
        declined_at (datetime.datetime | None):
        decline_reason (None | str):
    """

    id: str
    order: int
    name: str
    email: str
    role: WebhookEventDataRecipientsItemRole
    status: WebhookEventDataRecipientsItemStatus
    signed_at: datetime.datetime | None
    declined_at: datetime.datetime | None
    decline_reason: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order = self.order

        name = self.name

        email = self.email

        role = self.role.value

        status = self.status.value

        signed_at: None | str
        if isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        declined_at: None | str
        if isinstance(self.declined_at, datetime.datetime):
            declined_at = self.declined_at.isoformat()
        else:
            declined_at = self.declined_at

        decline_reason: None | str
        decline_reason = self.decline_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "order": order,
                "name": name,
                "email": email,
                "role": role,
                "status": status,
                "signed_at": signed_at,
                "declined_at": declined_at,
                "decline_reason": decline_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        order = _checks.integer(d.pop("order"))

        name = _checks.string(d.pop("name"))

        email = _checks.string(d.pop("email"))

        role = WebhookEventDataRecipientsItemRole(d.pop("role"))

        status = WebhookEventDataRecipientsItemStatus(d.pop("status"))

        def _parse_signed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)

                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            signed_at_type_1 = _checks.null(data)

            return signed_at_type_1

        signed_at = _parse_signed_at(d.pop("signed_at"))

        def _parse_declined_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                declined_at_type_0 = datetime.datetime.fromisoformat(data)

                return declined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            declined_at_type_1 = _checks.null(data)

            return declined_at_type_1

        declined_at = _parse_declined_at(d.pop("declined_at"))

        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decline_reason_type_0 = _checks.string(data)

                return decline_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            decline_reason_type_1 = _checks.null(data)

            return decline_reason_type_1

        decline_reason = _parse_decline_reason(d.pop("decline_reason"))

        webhook_event_data_recipients_item = cls(
            id=id,
            order=order,
            name=name,
            email=email,
            role=role,
            status=status,
            signed_at=signed_at,
            declined_at=declined_at,
            decline_reason=decline_reason,
        )

        return webhook_event_data_recipients_item
