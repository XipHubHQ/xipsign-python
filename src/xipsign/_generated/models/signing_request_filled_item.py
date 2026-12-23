from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..._unknown import UnknownValue
from ..models.signing_request_filled_item_kind import SigningRequestFilledItemKind

if TYPE_CHECKING:
    from ..models.signing_request_filled_item_value_type_0 import (
        SigningRequestFilledItemValueType0,
    )
    from ..models.signing_request_filled_item_value_type_1 import (
        SigningRequestFilledItemValueType1,
    )
    from ..models.signing_request_filled_item_value_type_2 import (
        SigningRequestFilledItemValueType2,
    )
    from ..models.signing_request_filled_item_value_type_3 import (
        SigningRequestFilledItemValueType3,
    )
    from ..models.signing_request_filled_item_value_type_4 import (
        SigningRequestFilledItemValueType4,
    )


T = TypeVar("T", bound="SigningRequestFilledItem")


@_attrs_define
class SigningRequestFilledItem:
    """
    Attributes:
        id (str):
        kind (SigningRequestFilledItemKind):
        document_id (str):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
        value (SigningRequestFilledItemValueType0 | SigningRequestFilledItemValueType1 |
            SigningRequestFilledItemValueType2 | SigningRequestFilledItemValueType3 | SigningRequestFilledItemValueType4 |
            UnknownValue):
    """

    id: str
    kind: SigningRequestFilledItemKind
    document_id: str
    page: int
    x: int
    y: int
    width: int
    height: int
    value: (
        SigningRequestFilledItemValueType0
        | SigningRequestFilledItemValueType1
        | SigningRequestFilledItemValueType2
        | SigningRequestFilledItemValueType3
        | SigningRequestFilledItemValueType4
        | UnknownValue
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.signing_request_filled_item_value_type_0 import (
            SigningRequestFilledItemValueType0,
        )
        from ..models.signing_request_filled_item_value_type_1 import (
            SigningRequestFilledItemValueType1,
        )
        from ..models.signing_request_filled_item_value_type_2 import (
            SigningRequestFilledItemValueType2,
        )
        from ..models.signing_request_filled_item_value_type_3 import (
            SigningRequestFilledItemValueType3,
        )

        id = self.id

        kind = self.kind.value

        document_id = self.document_id

        page = self.page

        x = self.x

        y = self.y

        width = self.width

        height = self.height

        value: dict[str, Any]
        if (
            isinstance(self.value, SigningRequestFilledItemValueType0)
            or isinstance(self.value, SigningRequestFilledItemValueType1)
            or isinstance(self.value, SigningRequestFilledItemValueType2)
            or isinstance(self.value, SigningRequestFilledItemValueType3)
        ):
            value = self.value.to_dict()
        else:
            value = self.value.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "document_id": document_id,
                "page": page,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_filled_item_value_type_0 import (
            SigningRequestFilledItemValueType0,
        )
        from ..models.signing_request_filled_item_value_type_1 import (
            SigningRequestFilledItemValueType1,
        )
        from ..models.signing_request_filled_item_value_type_2 import (
            SigningRequestFilledItemValueType2,
        )
        from ..models.signing_request_filled_item_value_type_3 import (
            SigningRequestFilledItemValueType3,
        )
        from ..models.signing_request_filled_item_value_type_4 import (
            SigningRequestFilledItemValueType4,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        kind = SigningRequestFilledItemKind(d.pop("kind"))

        document_id = _checks.string(d.pop("document_id"))

        page = _checks.integer(d.pop("page"))

        x = _checks.integer(d.pop("x"))

        y = _checks.integer(d.pop("y"))

        width = _checks.integer(d.pop("width"))

        height = _checks.integer(d.pop("height"))

        def _parse_value(
            data: object,
        ) -> (
            SigningRequestFilledItemValueType0
            | SigningRequestFilledItemValueType1
            | SigningRequestFilledItemValueType2
            | SigningRequestFilledItemValueType3
            | SigningRequestFilledItemValueType4
            | UnknownValue
        ):
            if _checks.later_kind(
                data,
                (
                    "text",
                    "day",
                    "checkbox",
                    "file",
                    "mark",
                ),
            ):
                return UnknownValue.from_dict(_checks.mapping(data))
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = SigningRequestFilledItemValueType0.from_dict(data)

                return value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_1 = SigningRequestFilledItemValueType1.from_dict(data)

                return value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = SigningRequestFilledItemValueType2.from_dict(data)

                return value_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_3 = SigningRequestFilledItemValueType3.from_dict(data)

                return value_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            value_type_4 = SigningRequestFilledItemValueType4.from_dict(data)

            return value_type_4

        value = _parse_value(d.pop("value"))

        signing_request_filled_item = cls(
            id=id,
            kind=kind,
            document_id=document_id,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
            value=value,
        )

        return signing_request_filled_item
