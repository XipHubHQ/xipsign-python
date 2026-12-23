from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

if TYPE_CHECKING:
    from ..models.signing_request_page_data_item_sender import (
        SigningRequestPageDataItemSender,
    )


T = TypeVar("T", bound="SigningRequestPageDataItem")


@_attrs_define
class SigningRequestPageDataItem:
    """
    Attributes:
        id (str):
        title (str):
        sender (SigningRequestPageDataItemSender):
        expires_at (datetime.datetime):
    """

    id: str
    title: str
    sender: SigningRequestPageDataItemSender
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        sender = self.sender.to_dict()

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "sender": sender,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_page_data_item_sender import (
            SigningRequestPageDataItemSender,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        title = _checks.string(d.pop("title"))

        sender = SigningRequestPageDataItemSender.from_dict(d.pop("sender"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        signing_request_page_data_item = cls(
            id=id,
            title=title,
            sender=sender,
            expires_at=expires_at,
        )

        return signing_request_page_data_item
