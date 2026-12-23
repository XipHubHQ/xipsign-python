"""
The SDK's defaults: the one place each is set, which the code and its specs read, and which a
call may replace with a value of its own.
"""

from typing import Final

WEBHOOK_TOLERANCE_SECONDS: Final = 300
"""
How far a webhook's `webhook-timestamp` may be from now, either way, in seconds, for
`verify_webhook` to take it, unless the call gives its own `tolerance_seconds`: Standard Webhooks'
five minutes.
"""

REQUEST_TIMEOUT_SECONDS: Final = 120
"""
How long a request may wait, in seconds, to connect, to send, to read and for a free connection,
each on its own, unless `XipSign` or `AsyncXipSign` is given its own `timeout`. It outlasts the
API's longest answer, as where it turns a file into a PDF.
"""

API_KEYS_URL: Final = "https://developer.xipsign.com/console/keys"
"""Where a key is made: the developer console's Keys, which the message for a missing key names."""
