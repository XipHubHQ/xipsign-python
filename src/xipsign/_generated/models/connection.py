from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks

if TYPE_CHECKING:
    from ..models.connection_organization import ConnectionOrganization


T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """
    Attributes:
        organization (ConnectionOrganization):
    """

    organization: ConnectionOrganization

    def to_dict(self) -> dict[str, Any]:
        organization = self.organization.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "organization": organization,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_organization import ConnectionOrganization

        d = dict(_checks.mapping(src_dict))
        organization = ConnectionOrganization.from_dict(d.pop("organization"))

        connection = cls(
            organization=organization,
        )

        return connection
