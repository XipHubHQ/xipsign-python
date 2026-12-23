from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.recipient_handed_off_event_data_recipients_item_role import (
    RecipientHandedOffEventDataRecipientsItemRole,
)
from ..models.recipient_handed_off_event_data_recipients_item_status import (
    RecipientHandedOffEventDataRecipientsItemStatus,
)

T = TypeVar("T", bound="RecipientHandedOffEventDataRecipientsItem")


@_attrs_define
class RecipientHandedOffEventDataRecipientsItem:
    """
    Attributes:
        id (str):
        order (int):
        name (str):
        email (str):
        role (RecipientHandedOffEventDataRecipientsItemRole):
        host_email (None | str):
        status (RecipientHandedOffEventDataRecipientsItemStatus):
        signed_at (datetime.datetime | None):
        approved_at (datetime.datetime | None):
        declined_at (datetime.datetime | None):
        decline_reason (None | str):
        handed_off_at (datetime.datetime | None):
        handed_off_to (None | str):
    """

    id: str
    order: int
    name: str
    email: str
    role: RecipientHandedOffEventDataRecipientsItemRole
    host_email: None | str
    status: RecipientHandedOffEventDataRecipientsItemStatus
    signed_at: datetime.datetime | None
    approved_at: datetime.datetime | None
    declined_at: datetime.datetime | None
    decline_reason: None | str
    handed_off_at: datetime.datetime | None
    handed_off_to: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order = self.order

        name = self.name

        email = self.email

        role = self.role.value

        host_email: None | str
        host_email = self.host_email

        status = self.status.value

        signed_at: None | str
        if isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        approved_at: None | str
        if isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        declined_at: None | str
        if isinstance(self.declined_at, datetime.datetime):
            declined_at = self.declined_at.isoformat()
        else:
            declined_at = self.declined_at

        decline_reason: None | str
        decline_reason = self.decline_reason

        handed_off_at: None | str
        if isinstance(self.handed_off_at, datetime.datetime):
            handed_off_at = self.handed_off_at.isoformat()
        else:
            handed_off_at = self.handed_off_at

        handed_off_to: None | str
        handed_off_to = self.handed_off_to

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "order": order,
                "name": name,
                "email": email,
                "role": role,
                "host_email": host_email,
                "status": status,
                "signed_at": signed_at,
                "approved_at": approved_at,
                "declined_at": declined_at,
                "decline_reason": decline_reason,
                "handed_off_at": handed_off_at,
                "handed_off_to": handed_off_to,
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

        role = RecipientHandedOffEventDataRecipientsItemRole(d.pop("role"))

        def _parse_host_email(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                host_email_type_0 = _checks.string(data)

                return host_email_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            host_email_type_1 = _checks.null(data)

            return host_email_type_1

        host_email = _parse_host_email(d.pop("host_email"))

        status = RecipientHandedOffEventDataRecipientsItemStatus(d.pop("status"))

        def _parse_signed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = _checks.date_time(data)

                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            signed_at_type_1 = _checks.null(data)

            return signed_at_type_1

        signed_at = _parse_signed_at(d.pop("signed_at"))

        def _parse_approved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = _checks.date_time(data)

                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            approved_at_type_1 = _checks.null(data)

            return approved_at_type_1

        approved_at = _parse_approved_at(d.pop("approved_at"))

        def _parse_declined_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                declined_at_type_0 = _checks.date_time(data)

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

        def _parse_handed_off_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handed_off_at_type_0 = _checks.date_time(data)

                return handed_off_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            handed_off_at_type_1 = _checks.null(data)

            return handed_off_at_type_1

        handed_off_at = _parse_handed_off_at(d.pop("handed_off_at"))

        def _parse_handed_off_to(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handed_off_to_type_0 = _checks.string(data)

                return handed_off_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            handed_off_to_type_1 = _checks.null(data)

            return handed_off_to_type_1

        handed_off_to = _parse_handed_off_to(d.pop("handed_off_to"))

        recipient_handed_off_event_data_recipients_item = cls(
            id=id,
            order=order,
            name=name,
            email=email,
            role=role,
            host_email=host_email,
            status=status,
            signed_at=signed_at,
            approved_at=approved_at,
            declined_at=declined_at,
            decline_reason=decline_reason,
            handed_off_at=handed_off_at,
            handed_off_to=handed_off_to,
        )

        return recipient_handed_off_event_data_recipients_item
