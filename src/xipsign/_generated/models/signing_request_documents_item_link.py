from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..._printing import unprinted

T = TypeVar("T", bound="SigningRequestDocumentsItemLink")


@_attrs_define
class SigningRequestDocumentsItemLink:
    """
    Attributes:
        url (str):
        expires_at (datetime.datetime):
    """

    url: str = _attrs_field(repr=unprinted)
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        url = _checks.string(d.pop("url"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        signing_request_documents_item_link = cls(
            url=url,
            expires_at=expires_at,
        )

        return signing_request_documents_item_link
