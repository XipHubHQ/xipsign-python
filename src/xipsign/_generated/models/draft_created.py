from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DraftCreated")


@_attrs_define
class DraftCreated:
    """
    Attributes:
        id (str):
        prepare_url (None | str):
        expires_at (datetime.datetime):
    """

    id: str
    prepare_url: None | str
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        prepare_url: None | str
        prepare_url = self.prepare_url

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "prepare_url": prepare_url,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_prepare_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prepare_url = _parse_prepare_url(d.pop("prepare_url"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        draft_created = cls(
            id=id,
            prepare_url=prepare_url,
            expires_at=expires_at,
        )

        return draft_created
