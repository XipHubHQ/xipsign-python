"""
The SDK's own messages, each what happened and what to do. Their text never holds a key, a secret
or a signature.
"""

from typing import Final

from .config import API_KEYS_URL

API_KEY_MISSING: Final = (
    f"XipSign needs your API key: XipSign(api_key=...). Make one at {API_KEYS_URL}."
)
"""`XipSign()` or `AsyncXipSign()` without a key a request can carry."""

WEBHOOK_UNVERIFIED: Final = "XipSign couldn't verify this webhook. Don't act on it."
"""`verify_webhook` with a request XipSign didn't sign with your secret."""
