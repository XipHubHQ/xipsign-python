from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="SigningRequestPageDataItemSender")


@_attrs_define
class SigningRequestPageDataItemSender:
    """
    Attributes:
        name (str):
    """

    name: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        signing_request_page_data_item_sender = cls(
            name=name,
        )

        return signing_request_page_data_item_sender
