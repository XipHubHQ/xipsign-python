"""
A value of a kind added to the API after this SDK was made: `filled[].value` of a signing request
today. It keeps what came, so the answer still reads and nothing in it is lost. The templates in
templates/ name this class where a union's members each name their kind.
"""

from collections.abc import Mapping
from typing import Any, Self

from attrs import define


@define
class UnknownValue:
    """
    A value whose `kind` the SDK doesn't list: the kind as the API sent it, and the value's other
    members in `additional_properties`.
    """

    kind: str
    additional_properties: dict[str, Any]

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        members = dict(src_dict)
        kind = members.pop("kind")
        return cls(kind=kind, additional_properties=members)

    def to_dict(self) -> dict[str, Any]:
        return {"kind": self.kind, **self.additional_properties}
