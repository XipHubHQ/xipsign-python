from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.search_envelopes_state import SearchEnvelopesState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SearchEnvelopes")


@_attrs_define
class SearchEnvelopes:
    """
    Attributes:
        q (str):
        state (SearchEnvelopesState | Unset):
        starting_after (str | Unset):
        ending_before (str | Unset):
        limit (int | Unset):  Default: 20.
    """

    q: str
    state: SearchEnvelopesState | Unset = UNSET
    starting_after: str | Unset = UNSET
    ending_before: str | Unset = UNSET
    limit: int | Unset = 20
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        q = self.q

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        starting_after = self.starting_after

        ending_before = self.ending_before

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "q": q,
            }
        )
        if state is not UNSET:
            field_dict["state"] = state
        if starting_after is not UNSET:
            field_dict["starting_after"] = starting_after
        if ending_before is not UNSET:
            field_dict["ending_before"] = ending_before
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        q = d.pop("q")

        _state = d.pop("state", UNSET)
        state: SearchEnvelopesState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = SearchEnvelopesState(_state)

        starting_after = d.pop("starting_after", UNSET)

        ending_before = d.pop("ending_before", UNSET)

        limit = d.pop("limit", UNSET)

        search_envelopes = cls(
            q=q,
            state=state,
            starting_after=starting_after,
            ending_before=ending_before,
            limit=limit,
        )

        search_envelopes.additional_properties = d
        return search_envelopes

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
