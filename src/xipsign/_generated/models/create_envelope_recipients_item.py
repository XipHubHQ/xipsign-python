from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ... import _checks
from ..models.create_envelope_recipients_item_role import (
    CreateEnvelopeRecipientsItemRole,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateEnvelopeRecipientsItem")


@_attrs_define
class CreateEnvelopeRecipientsItem:
    """
    Attributes:
        name (str):
        email (str):
        role (CreateEnvelopeRecipientsItemRole | Unset):  Default: CreateEnvelopeRecipientsItemRole.SIGNER.
    """

    name: str
    email: str
    role: CreateEnvelopeRecipientsItemRole | Unset = (
        CreateEnvelopeRecipientsItemRole.SIGNER
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "email": email,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        name = _checks.string(d.pop("name"))

        email = _checks.string(d.pop("email"))

        _role = d.pop("role", UNSET)
        role: CreateEnvelopeRecipientsItemRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = CreateEnvelopeRecipientsItemRole(_role)

        create_envelope_recipients_item = cls(
            name=name,
            email=email,
            role=role,
        )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional = prop_dict

            additional_properties[prop_name] = additional

        create_envelope_recipients_item.additional_properties = additional_properties
        return create_envelope_recipients_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
