from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sign_signing_request_fields_item_type_0 import (
        SignSigningRequestFieldsItemType0,
    )
    from ..models.sign_signing_request_fields_item_type_1 import (
        SignSigningRequestFieldsItemType1,
    )


T = TypeVar("T", bound="SignSigningRequest")


@_attrs_define
class SignSigningRequest:
    """
    Attributes:
        fields (list[SignSigningRequestFieldsItemType0 | SignSigningRequestFieldsItemType1] | Unset):
        time_zone (str | Unset):
        instruction (str | Unset):
        reference (str | Unset):
    """

    fields: (
        list[SignSigningRequestFieldsItemType0 | SignSigningRequestFieldsItemType1]
        | Unset
    ) = UNSET
    time_zone: str | Unset = UNSET
    instruction: str | Unset = UNSET
    reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sign_signing_request_fields_item_type_0 import (
            SignSigningRequestFieldsItemType0,
        )

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item: dict[str, Any]
                if isinstance(fields_item_data, SignSigningRequestFieldsItemType0):
                    fields_item = fields_item_data.to_dict()
                else:
                    fields_item = fields_item_data.to_dict()

                fields.append(fields_item)

        time_zone = self.time_zone

        instruction = self.instruction

        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fields is not UNSET:
            field_dict["fields"] = fields
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if instruction is not UNSET:
            field_dict["instruction"] = instruction
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sign_signing_request_fields_item_type_0 import (
            SignSigningRequestFieldsItemType0,
        )
        from ..models.sign_signing_request_fields_item_type_1 import (
            SignSigningRequestFieldsItemType1,
        )

        d = dict(src_dict)
        _fields = d.pop("fields", UNSET)
        fields: (
            list[SignSigningRequestFieldsItemType0 | SignSigningRequestFieldsItemType1]
            | Unset
        ) = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:

                def _parse_fields_item(
                    data: object,
                ) -> (
                    SignSigningRequestFieldsItemType0
                    | SignSigningRequestFieldsItemType1
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        fields_item_type_0 = (
                            SignSigningRequestFieldsItemType0.from_dict(data)
                        )

                        return fields_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    fields_item_type_1 = SignSigningRequestFieldsItemType1.from_dict(
                        data
                    )

                    return fields_item_type_1

                fields_item = _parse_fields_item(fields_item_data)

                fields.append(fields_item)

        time_zone = d.pop("time_zone", UNSET)

        instruction = d.pop("instruction", UNSET)

        reference = d.pop("reference", UNSET)

        sign_signing_request = cls(
            fields=fields,
            time_zone=time_zone,
            instruction=instruction,
            reference=reference,
        )

        sign_signing_request.additional_properties = d
        return sign_signing_request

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
