#!/bin/sh
# Generates the SDK from openapi.json: src/xipsign/_generated, by openapi-python-client as
# generator.yaml sets it, from its own templates and the SDK's copies of some of them in
# templates/, once scripts/sdk_document.py has written the document it reads, and
# src/xipsign/_document.py. Nothing in either is edited by hand.
# Run it with the project's environment on the PATH (uv sync --frozen, then .venv/bin).
set -eu
cd "$(dirname "$0")/.."

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python scripts/sdk_document.py "$work/openapi.json"
rm -rf src/xipsign/_generated
openapi-python-client generate \
  --path "$work/openapi.json" \
  --config generator.yaml \
  --custom-template-path templates \
  --meta none \
  --output-path src/xipsign/_generated \
  --fail-on-warning
python scripts/write_document.py
