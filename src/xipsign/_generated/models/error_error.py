from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
from ..models.error_error_code import ErrorErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="ErrorError")


@_attrs_define
class ErrorError:
    """
    Attributes:
        code (ErrorErrorCode):
        message (str):
        request_id (str):
        details (Any | Unset):
        valid_versions (list[str] | Unset):
    """

    code: ErrorErrorCode
    message: str
    request_id: str
    details: Any | Unset = UNSET
    valid_versions: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        message = self.message

        request_id = self.request_id

        details = self.details

        valid_versions: list[str] | Unset = UNSET
        if not isinstance(self.valid_versions, Unset):
            valid_versions = self.valid_versions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "message": message,
                "request_id": request_id,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details
        if valid_versions is not UNSET:
            field_dict["valid_versions"] = valid_versions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(_checks.mapping(src_dict))
        code = ErrorErrorCode(d.pop("code"))

        message = _checks.string(d.pop("message"))

        request_id = _checks.string(d.pop("request_id"))

        _details = d.pop("details", UNSET)
        details: Any | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = _details

        _valid_versions = d.pop("valid_versions", UNSET)
        valid_versions: list[str] | Unset = UNSET
        if _valid_versions is not UNSET:
            valid_versions = []
            for valid_versions_item_data in _checks.array(_valid_versions):
                valid_versions_item = _checks.string(valid_versions_item_data)

                valid_versions.append(valid_versions_item)

        error_error = cls(
            code=code,
            message=message,
            request_id=request_id,
            details=details,
            valid_versions=valid_versions,
        )

        return error_error
