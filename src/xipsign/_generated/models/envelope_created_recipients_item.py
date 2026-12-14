from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.envelope_created_recipients_item_role import (
    EnvelopeCreatedRecipientsItemRole,
)

T = TypeVar("T", bound="EnvelopeCreatedRecipientsItem")


@_attrs_define
class EnvelopeCreatedRecipientsItem:
    """
    Attributes:
        id (str):
        order (int):
        name (str):
        email (str):
        role (EnvelopeCreatedRecipientsItemRole):
    """

    id: str
    order: int
    name: str
    email: str
    role: EnvelopeCreatedRecipientsItemRole

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order = self.order

        name = self.name

        email = self.email

        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "order": order,
                "name": name,
                "email": email,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        id = _checks.string(d.pop("id"))

        order = _checks.integer(d.pop("order"))

        name = _checks.string(d.pop("name"))

        email = _checks.string(d.pop("email"))

        role = EnvelopeCreatedRecipientsItemRole(d.pop("role"))

        envelope_created_recipients_item = cls(
            id=id,
            order=order,
            name=name,
            email=email,
            role=role,
        )

        return envelope_created_recipients_item
