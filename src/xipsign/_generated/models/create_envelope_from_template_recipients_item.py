from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

T = TypeVar("T", bound="CreateEnvelopeFromTemplateRecipientsItem")


@_attrs_define
class CreateEnvelopeFromTemplateRecipientsItem:
    """
    Attributes:
        name (str):
        email (str):
    """

    name: str
    email: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        email = _checks.string(d.pop("email"))

        create_envelope_from_template_recipients_item = cls(
            name=name,
            email=email,
        )

        return create_envelope_from_template_recipients_item
