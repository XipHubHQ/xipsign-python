from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..._printing import unprinted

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
    prepare_url: None | str = _attrs_field(repr=unprinted)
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
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        def _parse_prepare_url(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                prepare_url_type_0 = _checks.string(data)

                return prepare_url_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            prepare_url_type_1 = _checks.null(data)

            return prepare_url_type_1

        prepare_url = _parse_prepare_url(d.pop("prepare_url"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        draft_created = cls(
            id=id,
            prepare_url=prepare_url,
            expires_at=expires_at,
        )

        return draft_created
