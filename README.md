# xipsign-sdk

XipSign's API for Python, generated from its OpenAPI document, and a check that each webhook came
from XipSign.

## Install

```sh
pip install xipsign-sdk
```

## Send a document

Make a key in the [developer console](https://developer.xipsign.com/console/keys), then:

```python
import base64
import os
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

from xipsign import XipSign
from xipsign.models import CreateEnvelope

xipsign = XipSign(api_key=os.environ["XIPSIGN_KEY"])
pdf = Path("Closing agreement.pdf").read_bytes()

response = xipsign.create_envelope(
    idempotency_key=str(uuid.uuid4()),
    body=CreateEnvelope.from_dict(
        {
            "title": "Closing agreement, 12 Alder Court",
            "documents": [
                {
                    "name": "Closing agreement.pdf",
                    "content_type": "application/pdf",
                    "content_base64": base64.b64encode(pdf).decode(),
                }
            ],
            "recipients": [
                {"name": "Jordan Reyes", "email": "jordan.reyes@example.com", "role": "signer"}
            ],
            "expires_at": (datetime.now(UTC) + timedelta(days=30)).isoformat(),
        }
    ),
)
```

Each method is an operation of the API, named by its operation id, and answers a `Response`.
`AsyncXipSign` has the same methods, each awaited.

## Verify a webhook

```python
import os

from xipsign import verify_webhook

event = verify_webhook(
    body=request.get_data(),
    headers=request.headers,
    secret=os.environ["XIPSIGN_WEBHOOK_SECRET"],
)
```

It answers the event, or raises a `WebhookVerificationError` whose `reason` says why.
