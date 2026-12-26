from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    Self,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define

from ... import _checks

if TYPE_CHECKING:
    from ..models.signing_request_filled_item_value_type_4_signer import (
        SigningRequestFilledItemValueType4Signer,
    )


T = TypeVar("T", bound="SigningRequestFilledItemValueType4")


@_attrs_define
class SigningRequestFilledItemValueType4:
    """
    Attributes:
        kind (Literal['mark']):
        mark_sha256 (str):
        signer (SigningRequestFilledItemValueType4Signer):
    """

    kind: Literal["mark"]
    mark_sha256: str
    signer: SigningRequestFilledItemValueType4Signer

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        mark_sha256 = self.mark_sha256

        signer = self.signer.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "mark_sha256": mark_sha256,
                "signer": signer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signing_request_filled_item_value_type_4_signer import (
            SigningRequestFilledItemValueType4Signer,
        )

        d = dict(_checks.mapping(src_dict))
        kind = cast(Literal["mark"], d.pop("kind"))
        if kind != "mark":
            raise ValueError(f"kind must match const 'mark', got '{kind}'")

        mark_sha256 = _checks.string(d.pop("mark_sha256"))

        signer = SigningRequestFilledItemValueType4Signer.from_dict(d.pop("signer"))

        signing_request_filled_item_value_type_4 = cls(
            kind=kind,
            mark_sha256=mark_sha256,
            signer=signer,
        )

        return signing_request_filled_item_value_type_4
