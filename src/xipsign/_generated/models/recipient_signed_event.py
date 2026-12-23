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
from ..models.recipient_signed_event_api_version import RecipientSignedEventApiVersion

if TYPE_CHECKING:
    from ..models.recipient_signed_event_data import RecipientSignedEventData


T = TypeVar("T", bound="RecipientSignedEvent")


@_attrs_define
class RecipientSignedEvent:
    """
    Attributes:
        id (str):
        type_ (Literal['recipient.signed']):
        api_version (RecipientSignedEventApiVersion):
        created_at (datetime.datetime):
        data (RecipientSignedEventData):
    """

    id: str
    type_: Literal["recipient.signed"]
    api_version: RecipientSignedEventApiVersion
    created_at: datetime.datetime
    data: RecipientSignedEventData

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
        from ..models.recipient_signed_event_data import RecipientSignedEventData

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        type_ = cast(Literal["recipient.signed"], d.pop("type"))
        if type_ != "recipient.signed":
            raise ValueError(f"type must match const 'recipient.signed', got '{type_}'")

        api_version = RecipientSignedEventApiVersion(d.pop("api_version"))

        created_at = _checks.date_time(d.pop("created_at"))

        data = RecipientSignedEventData.from_dict(d.pop("data"))

        recipient_signed_event = cls(
            id=id,
            type_=type_,
            api_version=api_version,
            created_at=created_at,
            data=data,
        )

        return recipient_signed_event
