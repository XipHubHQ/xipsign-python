"""
XipSign's API for Python, generated from its OpenAPI document, and a check that each webhook came
from XipSign.

`XipSign` and `AsyncXipSign` hold one method for each operation of the API, and `verify_webhook`
checks a delivery's signature. The models each method takes and answers are in `xipsign.models`.
"""

from ._document import API_VERSION
from ._generated.types import Response
from .client import AsyncXipSign, UnreadableAnswerError, XipSign
from .config import WEBHOOK_TOLERANCE_SECONDS
from .webhooks import (
    WebhookBody,
    WebhookHeaders,
    WebhookVerificationError,
    WebhookVerificationReason,
    verify_webhook,
)

__all__ = [
    "API_VERSION",
    "WEBHOOK_TOLERANCE_SECONDS",
    "AsyncXipSign",
    "Response",
    "UnreadableAnswerError",
    "WebhookBody",
    "WebhookHeaders",
    "WebhookVerificationError",
    "WebhookVerificationReason",
    "XipSign",
    "verify_webhook",
]
