from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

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
        d = dict(src_dict)
        code = ErrorErrorCode(d.pop("code"))

        message = d.pop("message")

        request_id = d.pop("request_id")

        details = d.pop("details", UNSET)

        valid_versions = cast(list[str], d.pop("valid_versions", UNSET))

        error_error = cls(
            code=code,
            message=message,
            request_id=request_id,
            details=details,
            valid_versions=valid_versions,
        )

        return error_error
