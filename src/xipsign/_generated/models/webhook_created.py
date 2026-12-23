from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..._printing import unprinted
from ..models.webhook_created_events_item import WebhookCreatedEventsItem

T = TypeVar("T", bound="WebhookCreated")


@_attrs_define
class WebhookCreated:
    """
    Attributes:
        id (str):
        url (str):
        events (list[WebhookCreatedEventsItem]):
        created_at (datetime.datetime):
        secret (None | str):
    """

    id: str
    url: str
    events: list[WebhookCreatedEventsItem]
    created_at: datetime.datetime
    secret: None | str = _attrs_field(repr=unprinted)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)

        created_at = self.created_at.isoformat()

        secret: None | str
        secret = self.secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "url": url,
                "events": events,
                "created_at": created_at,
                "secret": secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        url = _checks.string(d.pop("url"))

        events = []
        _events = _checks.array(d.pop("events"))
        for events_item_data in _events:
            events_item = WebhookCreatedEventsItem(events_item_data)

            events.append(events_item)

        created_at = _checks.date_time(d.pop("created_at"))

        def _parse_secret(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secret_type_0 = _checks.string(data)

                return secret_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            secret_type_1 = _checks.null(data)

            return secret_type_1

        secret = _parse_secret(d.pop("secret"))

        webhook_created = cls(
            id=id,
            url=url,
            events=events,
            created_at=created_at,
            secret=secret,
        )

        return webhook_created
