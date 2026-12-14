"""
The checks the generated models read each member of an answer by, in the JSON type the API's
document gives it, so that an answer of another shape raises rather than reading as the API's. Each
answers its value as it is, or raises `TypeError` or `ValueError`, which quote nothing. The
templates in templates/ write the calls, and only the generated client makes them.
"""

from collections.abc import Mapping
from typing import Any


def mapping(value: object) -> Mapping[str, Any]:
    """`value`, where it is a JSON object."""
    if not isinstance(value, Mapping):
        raise TypeError
    return value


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
