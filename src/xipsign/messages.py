"""
The SDK's own messages, each what happened and what to do. Their text never holds a key, a secret
or a signature.
"""

from typing import Final

from .config import API_KEYS_URL

API_KEY_MISSING: Final = (
    "XipSign needs your API key or access token: XipSign(api_key=...). "
    f"Make a key at {API_KEYS_URL}."
)
"""`XipSign()` or `AsyncXipSign()` without a key a request can carry."""

BASE_URL_NOT_HTTPS: Final = "base_url needs an https address."
"""`XipSign()` or `AsyncXipSign()` with a `base_url` that is neither https nor http on localhost."""

ANSWER_UNREADABLE: Final = "The answer couldn't be read."
"""A method whose answer isn't the API's: `UnreadableAnswerError`, which quotes none of it."""

WEBHOOK_UNVERIFIED: Final = "XipSign couldn't verify this webhook. Don't act on it."
"""`verify_webhook` with a request XipSign didn't sign with your secret."""
