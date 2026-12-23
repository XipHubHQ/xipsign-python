from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    Self,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define

from ... import _checks
from ..models.recipient_handed_off_event_api_version import (
    RecipientHandedOffEventApiVersion,
)

if TYPE_CHECKING:
    from ..models.recipient_handed_off_event_data import RecipientHandedOffEventData


T = TypeVar("T", bound="RecipientHandedOffEvent")


@_attrs_define
class RecipientHandedOffEvent:
    """
    Attributes:
        id (str):
        type_ (Literal['recipient.handed_off']):
        api_version (RecipientHandedOffEventApiVersion):
        created_at (datetime.datetime):
        data (RecipientHandedOffEventData):
    """

    id: str
    type_: Literal["recipient.handed_off"]
    api_version: RecipientHandedOffEventApiVersion
    created_at: datetime.datetime
    data: RecipientHandedOffEventData

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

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
        from ..models.recipient_handed_off_event_data import RecipientHandedOffEventData

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        type_ = cast(Literal["recipient.handed_off"], d.pop("type"))
        if type_ != "recipient.handed_off":
            raise ValueError(
                f"type must match const 'recipient.handed_off', got '{type_}'"
            )

        api_version = RecipientHandedOffEventApiVersion(d.pop("api_version"))

        created_at = _checks.date_time(d.pop("created_at"))

        data = RecipientHandedOffEventData.from_dict(d.pop("data"))

        recipient_handed_off_event = cls(
            id=id,
            type_=type_,
            api_version=api_version,
            created_at=created_at,
            data=data,
        )

        return recipient_handed_off_event
