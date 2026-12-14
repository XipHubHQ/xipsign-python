from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.create_envelope_from_template_recipients_item import (
        CreateEnvelopeFromTemplateRecipientsItem,
    )


T = TypeVar("T", bound="CreateEnvelopeFromTemplate")


@_attrs_define
class CreateEnvelopeFromTemplate:
    """
    Attributes:
        title (str):
        recipients (list[CreateEnvelopeFromTemplateRecipientsItem]):
        expires_at (datetime.datetime):
    """

    title: str
    recipients: list[CreateEnvelopeFromTemplateRecipientsItem]
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "recipients": recipients,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_envelope_from_template_recipients_item import (
            CreateEnvelopeFromTemplateRecipientsItem,
        )

        d = dict(src_dict)
        title = d.pop("title")

        recipients = []
        _recipients = d.pop("recipients")
        for recipients_item_data in _recipients:
            recipients_item = CreateEnvelopeFromTemplateRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        create_envelope_from_template = cls(
            title=title,
            recipients=recipients,
            expires_at=expires_at,
        )

        create_envelope_from_template.additional_properties = d
        return create_envelope_from_template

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
