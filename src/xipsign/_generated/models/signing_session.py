from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..._printing import unprinted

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
    embed_url: None | str = _attrs_field(repr=unprinted)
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
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        envelope_id = _checks.string(d.pop("envelope_id"))

        recipient_id = _checks.string(d.pop("recipient_id"))

        origin = _checks.string(d.pop("origin"))

        def _parse_embed_url(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                embed_url_type_0 = _checks.string(data)

                return embed_url_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            embed_url_type_1 = _checks.null(data)

            return embed_url_type_1

        embed_url = _parse_embed_url(d.pop("embed_url"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        signing_session = cls(
            id=id,
            envelope_id=envelope_id,
            recipient_id=recipient_id,
            origin=origin,
            embed_url=embed_url,
            expires_at=expires_at,
        )

        return signing_session
