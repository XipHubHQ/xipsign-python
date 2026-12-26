from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_envelope_routing import CreateEnvelopeRouting
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_envelope_documents_item import CreateEnvelopeDocumentsItem
    from ..models.create_envelope_fields_item_type_0 import (
        CreateEnvelopeFieldsItemType0,
    )
    from ..models.create_envelope_fields_item_type_1 import (
        CreateEnvelopeFieldsItemType1,
    )
    from ..models.create_envelope_fields_item_type_2 import (
        CreateEnvelopeFieldsItemType2,
    )
    from ..models.create_envelope_fields_item_type_3 import (
        CreateEnvelopeFieldsItemType3,
    )
    from ..models.create_envelope_fields_item_type_4 import (
        CreateEnvelopeFieldsItemType4,
    )
    from ..models.create_envelope_fields_item_type_5 import (
        CreateEnvelopeFieldsItemType5,
    )
    from ..models.create_envelope_fields_item_type_6 import (
        CreateEnvelopeFieldsItemType6,
    )
    from ..models.create_envelope_recipients_item import CreateEnvelopeRecipientsItem


T = TypeVar("T", bound="CreateEnvelope")


@_attrs_define
class CreateEnvelope:
    """
    Attributes:
        title (str):
        documents (list[CreateEnvelopeDocumentsItem]):
        recipients (list[CreateEnvelopeRecipientsItem]):
        expires_at (datetime.datetime):
        routing (CreateEnvelopeRouting | Unset):  Default: CreateEnvelopeRouting.IN_ORDER.
        fields (list[CreateEnvelopeFieldsItemType0 | CreateEnvelopeFieldsItemType1 | CreateEnvelopeFieldsItemType2 |
            CreateEnvelopeFieldsItemType3 | CreateEnvelopeFieldsItemType4 | CreateEnvelopeFieldsItemType5 |
            CreateEnvelopeFieldsItemType6] | Unset):
    """

    title: str
    documents: list[CreateEnvelopeDocumentsItem]
    recipients: list[CreateEnvelopeRecipientsItem]
    expires_at: datetime.datetime
    routing: CreateEnvelopeRouting | Unset = CreateEnvelopeRouting.IN_ORDER
    fields: (
        list[
            CreateEnvelopeFieldsItemType0
            | CreateEnvelopeFieldsItemType1
            | CreateEnvelopeFieldsItemType2
            | CreateEnvelopeFieldsItemType3
            | CreateEnvelopeFieldsItemType4
            | CreateEnvelopeFieldsItemType5
            | CreateEnvelopeFieldsItemType6
        ]
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_envelope_fields_item_type_0 import (
            CreateEnvelopeFieldsItemType0,
        )
        from ..models.create_envelope_fields_item_type_1 import (
            CreateEnvelopeFieldsItemType1,
        )
        from ..models.create_envelope_fields_item_type_2 import (
            CreateEnvelopeFieldsItemType2,
        )
        from ..models.create_envelope_fields_item_type_3 import (
            CreateEnvelopeFieldsItemType3,
        )
        from ..models.create_envelope_fields_item_type_4 import (
            CreateEnvelopeFieldsItemType4,
        )
        from ..models.create_envelope_fields_item_type_5 import (
            CreateEnvelopeFieldsItemType5,
        )

        title = self.title

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        expires_at = self.expires_at.isoformat()

        routing: str | Unset = UNSET
        if not isinstance(self.routing, Unset):
            routing = self.routing.value

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item: dict[str, Any]
                if (
                    isinstance(fields_item_data, CreateEnvelopeFieldsItemType0)
                    or isinstance(fields_item_data, CreateEnvelopeFieldsItemType1)
                    or isinstance(fields_item_data, CreateEnvelopeFieldsItemType2)
                    or isinstance(fields_item_data, CreateEnvelopeFieldsItemType3)
                    or isinstance(fields_item_data, CreateEnvelopeFieldsItemType4)
                    or isinstance(fields_item_data, CreateEnvelopeFieldsItemType5)
                ):
                    fields_item = fields_item_data.to_dict()
                else:
                    fields_item = fields_item_data.to_dict()

                fields.append(fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "documents": documents,
                "recipients": recipients,
                "expires_at": expires_at,
            }
        )
        if routing is not UNSET:
            field_dict["routing"] = routing
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_envelope_documents_item import CreateEnvelopeDocumentsItem
        from ..models.create_envelope_fields_item_type_0 import (
            CreateEnvelopeFieldsItemType0,
        )
        from ..models.create_envelope_fields_item_type_1 import (
            CreateEnvelopeFieldsItemType1,
        )
        from ..models.create_envelope_fields_item_type_2 import (
            CreateEnvelopeFieldsItemType2,
        )
        from ..models.create_envelope_fields_item_type_3 import (
            CreateEnvelopeFieldsItemType3,
        )
        from ..models.create_envelope_fields_item_type_4 import (
            CreateEnvelopeFieldsItemType4,
        )
        from ..models.create_envelope_fields_item_type_5 import (
            CreateEnvelopeFieldsItemType5,
        )
        from ..models.create_envelope_fields_item_type_6 import (
            CreateEnvelopeFieldsItemType6,
        )
        from ..models.create_envelope_recipients_item import (
            CreateEnvelopeRecipientsItem,
        )

        d = dict(src_dict)
        title = d.pop("title")

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = CreateEnvelopeDocumentsItem.from_dict(documents_item_data)

            documents.append(documents_item)

        recipients = []
        _recipients = d.pop("recipients")
        for recipients_item_data in _recipients:
            recipients_item = CreateEnvelopeRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _routing = d.pop("routing", UNSET)
        routing: CreateEnvelopeRouting | Unset
        if isinstance(_routing, Unset):
            routing = UNSET
        else:
            routing = CreateEnvelopeRouting(_routing)

        _fields = d.pop("fields", UNSET)
        fields: (
            list[
                CreateEnvelopeFieldsItemType0
                | CreateEnvelopeFieldsItemType1
                | CreateEnvelopeFieldsItemType2
                | CreateEnvelopeFieldsItemType3
                | CreateEnvelopeFieldsItemType4
                | CreateEnvelopeFieldsItemType5
                | CreateEnvelopeFieldsItemType6
            ]
            | Unset
        ) = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:

                def _parse_fields_item(
                    data: object,
                ) -> (
                    CreateEnvelopeFieldsItemType0
                    | CreateEnvelopeFieldsItemType1
                    | CreateEnvelopeFieldsItemType2
                    | CreateEnvelopeFieldsItemType3
                    | CreateEnvelopeFieldsItemType4
                    | CreateEnvelopeFieldsItemType5
                    | CreateEnvelopeFieldsItemType6
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_0 = CreateEnvelopeFieldsItemType0.from_dict(
                            data
                        )

                        return fields_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_1 = CreateEnvelopeFieldsItemType1.from_dict(
                            data
                        )

                        return fields_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_2 = CreateEnvelopeFieldsItemType2.from_dict(
                            data
                        )

                        return fields_item_type_2
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_3 = CreateEnvelopeFieldsItemType3.from_dict(
                            data
                        )

                        return fields_item_type_3
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_4 = CreateEnvelopeFieldsItemType4.from_dict(
                            data
                        )

                        return fields_item_type_4
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_5 = CreateEnvelopeFieldsItemType5.from_dict(
                            data
                        )

                        return fields_item_type_5
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    fields_item_type_6 = CreateEnvelopeFieldsItemType6.from_dict(data)

                    return fields_item_type_6

                fields_item = _parse_fields_item(fields_item_data)

                fields.append(fields_item)

        create_envelope = cls(
            title=title,
            documents=documents,
            recipients=recipients,
            expires_at=expires_at,
            routing=routing,
            fields=fields,
        )

        create_envelope.additional_properties = d
        return create_envelope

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
