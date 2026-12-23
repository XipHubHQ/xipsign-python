from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

if TYPE_CHECKING:
    from ..models.signing_request_page_data_item import SigningRequestPageDataItem


T = TypeVar("T", bound="SigningRequestPage")


@_attrs_define
class SigningRequestPage:
    """
    Attributes:
        data (list[SigningRequestPageDataItem]):
        has_more (bool):
        next_cursor (None | str):
        previous_cursor (None | str):
    """

    data: list[SigningRequestPageDataItem]
    has_more: bool
    next_cursor: None | str
    previous_cursor: None | str

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        next_cursor: None | str
        next_cursor = self.next_cursor

        previous_cursor: None | str
        previous_cursor = self.previous_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "has_more": has_more,
                "next_cursor": next_cursor,
                "previous_cursor": previous_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_page_data_item import SigningRequestPageDataItem

        d = dict(_checks.mapping(src_dict))
        data = []
        _data = _checks.array(d.pop("data"))
        for data_item_data in _data:
            data_item = SigningRequestPageDataItem.from_dict(data_item_data)

            data.append(data_item)

        has_more = _checks.boolean(d.pop("has_more"))

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_cursor_type_0 = _checks.string(data)

                return next_cursor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            next_cursor_type_1 = _checks.null(data)

            return next_cursor_type_1

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        def _parse_previous_cursor(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_cursor_type_0 = _checks.string(data)

                return previous_cursor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            previous_cursor_type_1 = _checks.null(data)

            return previous_cursor_type_1

        previous_cursor = _parse_previous_cursor(d.pop("previous_cursor"))

        signing_request_page = cls(
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
            previous_cursor=previous_cursor,
        )

        return signing_request_page
