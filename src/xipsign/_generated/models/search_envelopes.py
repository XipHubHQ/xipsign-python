from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ... import _checks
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

    def to_dict(self) -> dict[str, Any]:
        q = self.q

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        starting_after = self.starting_after

        ending_before = self.ending_before

        limit = self.limit

        field_dict: dict[str, Any] = {}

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
        d = dict(_checks.mapping(src_dict))
        q = _checks.string(d.pop("q"))

        _state = d.pop("state", UNSET)
        state: SearchEnvelopesState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = SearchEnvelopesState(_state)

        _starting_after = d.pop("starting_after", UNSET)
        starting_after: str | Unset
        if isinstance(_starting_after, Unset):
            starting_after = UNSET
        else:
            starting_after = _checks.string(_starting_after)

        _ending_before = d.pop("ending_before", UNSET)
        ending_before: str | Unset
        if isinstance(_ending_before, Unset):
            ending_before = UNSET
        else:
            ending_before = _checks.string(_ending_before)

        _limit = d.pop("limit", UNSET)
        limit: int | Unset
        if isinstance(_limit, Unset):
            limit = UNSET
        else:
            limit = _checks.integer(_limit)

        search_envelopes = cls(
            q=q,
            state=state,
            starting_after=starting_after,
            ending_before=ending_before,
            limit=limit,
        )

        return search_envelopes
