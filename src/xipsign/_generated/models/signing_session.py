from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SigningSession")


@_attrs_define
class SigningSession:
    """
    Attributes:
        id (str):
        envelope_id (str):
        recipient_id (str):
        origin (str):
        embed_url (None | str):
        expires_at (datetime.datetime):
    """

    id: str
    envelope_id: str
    recipient_id: str
    origin: str
    embed_url: None | str
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        envelope_id = self.envelope_id

        recipient_id = self.recipient_id

        origin = self.origin

        embed_url: None | str
        embed_url = self.embed_url

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "envelope_id": envelope_id,
                "recipient_id": recipient_id,
                "origin": origin,
                "embed_url": embed_url,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        envelope_id = d.pop("envelope_id")

        recipient_id = d.pop("recipient_id")

        origin = d.pop("origin")

        def _parse_embed_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        embed_url = _parse_embed_url(d.pop("embed_url"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        signing_session = cls(
            id=id,
            envelope_id=envelope_id,
            recipient_id=recipient_id,
            origin=origin,
            embed_url=embed_url,
            expires_at=expires_at,
        )

        return signing_session
