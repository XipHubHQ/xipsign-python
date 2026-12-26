from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..._printing import unprinted

T = TypeVar("T", bound="SealedCopyDownload")


@_attrs_define
class SealedCopyDownload:
    """
    Attributes:
        size_bytes (int):
        sha256 (str):
        sealed_at (datetime.datetime):
        url (str):
        expires_at (datetime.datetime):
    """

    size_bytes: int
    sha256: str
    sealed_at: datetime.datetime
    url: str = _attrs_field(repr=unprinted)
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        size_bytes = self.size_bytes

        sha256 = self.sha256

        sealed_at = self.sealed_at.isoformat()

        url = self.url

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "size_bytes": size_bytes,
                "sha256": sha256,
                "sealed_at": sealed_at,
                "url": url,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        size_bytes = _checks.integer(d.pop("size_bytes"))

        sha256 = _checks.string(d.pop("sha256"))

        sealed_at = _checks.date_time(d.pop("sealed_at"))

        url = _checks.string(d.pop("url"))

        expires_at = _checks.date_time(d.pop("expires_at"))

        sealed_copy_download = cls(
            size_bytes=size_bytes,
            sha256=sha256,
            sealed_at=sealed_at,
            url=url,
            expires_at=expires_at,
        )

        return sealed_copy_download
