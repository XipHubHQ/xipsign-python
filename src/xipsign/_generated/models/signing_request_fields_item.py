from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.signing_request_fields_item_kind import SigningRequestFieldsItemKind

if TYPE_CHECKING:
    from ..models.signing_request_fields_item_attached_type_0 import (
        SigningRequestFieldsItemAttachedType0,
    )
    from ..models.signing_request_fields_item_shown_when_type_0 import (
        SigningRequestFieldsItemShownWhenType0,
    )


T = TypeVar("T", bound="SigningRequestFieldsItem")


@_attrs_define
class SigningRequestFieldsItem:
    """
    Attributes:
        id (str):
        kind (SigningRequestFieldsItemKind):
        document_id (str):
        page (int):
        x (int):
        y (int):
        width (int):
        height (int):
        text (None | str):
        checked (bool | None):
        shown_when (None | SigningRequestFieldsItemShownWhenType0):
        label (None | str):
        attached (None | SigningRequestFieldsItemAttachedType0):
        max_bytes (int | None):
    """

    id: str
    kind: SigningRequestFieldsItemKind
    document_id: str
    page: int
    x: int
    y: int
    width: int
    height: int
    text: None | str
    checked: bool | None
    shown_when: None | SigningRequestFieldsItemShownWhenType0
    label: None | str
    attached: None | SigningRequestFieldsItemAttachedType0
    max_bytes: int | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.signing_request_fields_item_attached_type_0 import (
            SigningRequestFieldsItemAttachedType0,
        )
        from ..models.signing_request_fields_item_shown_when_type_0 import (
            SigningRequestFieldsItemShownWhenType0,
        )

        id = self.id

        kind = self.kind.value

        document_id = self.document_id

        page = self.page

        x = self.x

        y = self.y

        width = self.width

        height = self.height

        text: None | str
        text = self.text

        checked: bool | None
        checked = self.checked

        shown_when: dict[str, Any] | None
        if isinstance(self.shown_when, SigningRequestFieldsItemShownWhenType0):
            shown_when = self.shown_when.to_dict()
        else:
            shown_when = self.shown_when

        label: None | str
        label = self.label

        attached: dict[str, Any] | None
        if isinstance(self.attached, SigningRequestFieldsItemAttachedType0):
            attached = self.attached.to_dict()
        else:
            attached = self.attached

        max_bytes: int | None
        max_bytes = self.max_bytes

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
                "text": text,
                "checked": checked,
                "shown_when": shown_when,
                "label": label,
                "attached": attached,
                "max_bytes": max_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_fields_item_attached_type_0 import (
            SigningRequestFieldsItemAttachedType0,
        )
        from ..models.signing_request_fields_item_shown_when_type_0 import (
            SigningRequestFieldsItemShownWhenType0,
        )

        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        kind = SigningRequestFieldsItemKind(d.pop("kind"))

        document_id = _checks.string(d.pop("document_id"))

        page = _checks.integer(d.pop("page"))

        x = _checks.integer(d.pop("x"))

        y = _checks.integer(d.pop("y"))

        width = _checks.integer(d.pop("width"))

        height = _checks.integer(d.pop("height"))

        def _parse_text(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                text_type_0 = _checks.string(data)

                return text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            text_type_1 = _checks.null(data)

            return text_type_1

        text = _parse_text(d.pop("text"))

        def _parse_checked(data: object) -> bool | None:
            if data is None:
                return data
            try:
                if not isinstance(data, bool):
                    raise TypeError()
                checked_type_0 = _checks.boolean(data)

                return checked_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            checked_type_1 = _checks.null(data)

            return checked_type_1

        checked = _parse_checked(d.pop("checked"))

        def _parse_shown_when(
            data: object,
        ) -> None | SigningRequestFieldsItemShownWhenType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shown_when_type_0 = SigningRequestFieldsItemShownWhenType0.from_dict(
                    data
                )

                return shown_when_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            shown_when_type_1 = _checks.null(data)

            return shown_when_type_1

        shown_when = _parse_shown_when(d.pop("shown_when"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                label_type_0 = _checks.string(data)

                return label_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            label_type_1 = _checks.null(data)

            return label_type_1

        label = _parse_label(d.pop("label"))

        def _parse_attached(
            data: object,
        ) -> None | SigningRequestFieldsItemAttachedType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                attached_type_0 = SigningRequestFieldsItemAttachedType0.from_dict(data)

                return attached_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            attached_type_1 = _checks.null(data)

            return attached_type_1

        attached = _parse_attached(d.pop("attached"))

        def _parse_max_bytes(data: object) -> int | None:
            if data is None:
                return data
            try:
                if not (isinstance(data, int) and not isinstance(data, bool)):
                    raise TypeError()
                max_bytes_type_0 = _checks.integer(data)

                return max_bytes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (data is None):
                raise TypeError()
            max_bytes_type_1 = _checks.null(data)

            return max_bytes_type_1

        max_bytes = _parse_max_bytes(d.pop("max_bytes"))

        signing_request_fields_item = cls(
            id=id,
            kind=kind,
            document_id=document_id,
            page=page,
            x=x,
            y=y,
            width=width,
            height=height,
            text=text,
            checked=checked,
            shown_when=shown_when,
            label=label,
            attached=attached,
            max_bytes=max_bytes,
        )

        return signing_request_fields_item
