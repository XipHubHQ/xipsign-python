"""
The checks the generated models read an answer's members by, in the JSON type the API's document
gives each, so that an answer of another shape raises rather than reading as the API's. Each answers
its value as it is, or raises `TypeError` or `ValueError`, which quote nothing, but for
`later_kind`, which answers yes or no. A day, a list's value and a constant are read by the
generator's own lines. The templates in templates/ write the calls, and only the generated client
makes them.
"""

import datetime
import re
from collections.abc import Mapping
from typing import Any, Final

_DATE_TIME: Final = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}[Tt]([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?"
    r"([Zz]|[+-]([01][0-9]|2[0-3]):[0-5][0-9])"
)
"""RFC 3339's date-time: a date, a time and an offset, each written in full."""


def mapping(value: object) -> Mapping[str, Any]:
    """`value`, where it is a JSON object."""
    if not isinstance(value, Mapping):
        raise TypeError
    return value


def later_kind(value: object, known: tuple[str, ...]) -> bool:
    """Whether `value` is an object of a kind not among `known`: one added to the API later."""
    if not isinstance(value, Mapping):
        return False
    kind = value.get("kind")
    return isinstance(kind, str) and kind not in known


def array(value: object) -> list[Any]:
    """`value`, where it is a JSON array."""
    if not isinstance(value, list):
        raise TypeError
    return value


def string(value: object) -> str:
    """`value`, where it is a JSON string."""
    if not isinstance(value, str):
        raise TypeError
    return value


def integer(value: object) -> int:
    """`value`, where it is a JSON number with no fraction, which `json` reads as an `int`."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError
    return value


def number(value: object) -> float:
    """`value`, where it is a JSON number."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise TypeError
    return value


def boolean(value: object) -> bool:
    """`value`, where it is `true` or `false`."""
    if not isinstance(value, bool):
        raise TypeError
    return value


def null(value: object) -> None:
    """Nothing, where `value` is `null`."""
    if value is not None:
        raise TypeError


def date_time(value: object) -> datetime.datetime:
    """`value` as a moment, where it is RFC 3339's date-time: a date, a time and an offset."""
    if not isinstance(value, str):
        raise TypeError
    if _DATE_TIME.fullmatch(value) is None:
        raise ValueError
    try:
        return datetime.datetime.fromisoformat(value.upper())
    except ValueError:
        raise ValueError from None
