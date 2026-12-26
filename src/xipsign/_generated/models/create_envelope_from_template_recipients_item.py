from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateEnvelopeFromTemplateRecipientsItem")


@_attrs_define
class CreateEnvelopeFromTemplateRecipientsItem:
    """
    Attributes:
        name (str):
        email (str):
        host_email (str | Unset):
    """

    name: str
    email: str
    host_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email

        host_email = self.host_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "email": email,
            }
        )
        if host_email is not UNSET:
            field_dict["host_email"] = host_email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        email = d.pop("email")

        host_email = d.pop("host_email", UNSET)

        create_envelope_from_template_recipients_item = cls(
            name=name,
            email=email,
            host_email=host_email,
        )

        create_envelope_from_template_recipients_item.additional_properties = d
        return create_envelope_from_template_recipients_item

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
