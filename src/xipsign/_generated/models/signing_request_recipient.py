from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.signing_request_recipient_role import SigningRequestRecipientRole
from ..models.signing_request_recipient_status import SigningRequestRecipientStatus

T = TypeVar("T", bound="SigningRequestRecipient")


@_attrs_define
class SigningRequestRecipient:
    """
    Attributes:
        id (str):
        order (int):
        name (str):
        email (str):
        role (SigningRequestRecipientRole):
        status (SigningRequestRecipientStatus):
    """

    id: str
    order: int
    name: str
    email: str
    role: SigningRequestRecipientRole
    status: SigningRequestRecipientStatus

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order = self.order

        name = self.name

        email = self.email

        role = self.role.value

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "order": order,
                "name": name,
                "email": email,
                "role": role,
                "status": status,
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

        role = SigningRequestRecipientRole(d.pop("role"))

        status = SigningRequestRecipientStatus(d.pop("status"))

        signing_request_recipient = cls(
            id=id,
            order=order,
            name=name,
            email=email,
            role=role,
            status=status,
        )

        return signing_request_recipient
