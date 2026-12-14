from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.envelope_page_data_item_state import EnvelopePageDataItemState
from ..models.envelope_page_data_item_status import EnvelopePageDataItemStatus

T = TypeVar("T", bound="EnvelopePageDataItem")


@_attrs_define
class EnvelopePageDataItem:
    """
    Attributes:
        id (str):
        title (str):
        status (EnvelopePageDataItemStatus):
        recipients (list[str]):
        waiting_on (list[str]):
        declined_by (None | str):
        updated_at (datetime.datetime):
        state (EnvelopePageDataItemState):
    """

    id: str
    title: str
    status: EnvelopePageDataItemStatus
    recipients: list[str]
    waiting_on: list[str]
    declined_by: None | str
    updated_at: datetime.datetime
    state: EnvelopePageDataItemState

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        status = self.status.value

        recipients = self.recipients

        waiting_on = self.waiting_on

        declined_by: None | str
        declined_by = self.declined_by

        updated_at = self.updated_at.isoformat()

        state = self.state.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "status": status,
                "recipients": recipients,
                "waiting_on": waiting_on,
                "declined_by": declined_by,
                "updated_at": updated_at,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        title = _checks.string(d.pop("title"))

        status = EnvelopePageDataItemStatus(d.pop("status"))

        recipients = []
        _recipients = _checks.array(d.pop("recipients"))
        for recipients_item_data in _recipients:
            recipients_item = _checks.string(recipients_item_data)

            recipients.append(recipients_item)

        waiting_on = []
        _waiting_on = _checks.array(d.pop("waiting_on"))
        for waiting_on_item_data in _waiting_on:
            waiting_on_item = _checks.string(waiting_on_item_data)

            waiting_on.append(waiting_on_item)

        def _parse_declined_by(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                declined_by_type_0 = _checks.string(data)

                return declined_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            declined_by_type_1 = _checks.null(data)

            return declined_by_type_1

        declined_by = _parse_declined_by(d.pop("declined_by"))

        updated_at = _checks.date_time(d.pop("updated_at"))

        state = EnvelopePageDataItemState(d.pop("state"))

        envelope_page_data_item = cls(
            id=id,
            title=title,
            status=status,
            recipients=recipients,
            waiting_on=waiting_on,
            declined_by=declined_by,
            updated_at=updated_at,
            state=state,
        )

        return envelope_page_data_item
