"""
Writes the document the generator reads to the file it is given: openapi.json, with every webhook's
event read by one schema, `WebhookEvent`. openapi.json gives an event of a recipient's turn a schema
of its own, which is `WebhookEvent`'s but for its one `type` and the `recipient_id` its `data` ends
with. Read by the one schema, an event keeps that member as it came, and the model answers it by the
`recipient_id` templates/events.jinja gives it. An event of any other shape stops the script.
scripts/generate.sh runs it before the generator.
"""

import copy
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

EVENT = "WebhookEvent"
"""The schema every event is read by."""


def turn_of(event: dict[str, Any], name: str) -> dict[str, Any]:
    """The schema of `name`, an event of a recipient's turn, as openapi.json writes it."""
    turn = copy.deepcopy(event)
    turn["properties"]["type"] = {"type": "string", "const": name}
    data = turn["properties"]["data"]
    data["properties"]["recipient_id"] = data["properties"]["id"]
    data["required"].append("recipient_id")
    return turn


def one_event(document: dict[str, Any]) -> dict[str, Any]:
    """`document`, with every event it sends read by the one schema, which names them all."""
    written = copy.deepcopy(document)
    webhooks = written.pop("webhooks")
    schemas = written["components"]["schemas"]
    event = schemas[EVENT]
    if "recipient_id" in event["properties"]["data"]["properties"]:
        raise ValueError(f"openapi.json gives {EVENT} a recipient_id of its own")
    for name, webhook in webhooks.items():
        content = webhook["post"]["requestBody"]["content"]["application/json"]
        schema = content["schema"]["$ref"].rsplit("/", 1)[-1]
        if schema == EVENT and name in event["properties"]["type"]["enum"]:
            continue
        if schemas.pop(schema, None) != turn_of(event, name):
            raise ValueError(f"openapi.json gives {json.dumps(name)} a schema this SDK can't read")
    event["properties"]["type"]["enum"] = list(webhooks)
    event["properties"]["data"]["additionalProperties"] = True
    return written


def main() -> None:
    document = json.loads((ROOT / "openapi.json").read_text(encoding="utf-8"))
    Path(sys.argv[1]).write_text(json.dumps(one_event(document)), encoding="utf-8")


if __name__ == "__main__":
    main()
