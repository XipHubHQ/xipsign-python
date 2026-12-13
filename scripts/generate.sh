#!/bin/sh
# Generates the SDK from openapi.json: src/xipsign/_generated, by openapi-python-client as
# generator.yaml sets it, and src/xipsign/_document.py. Nothing in either is edited by hand.
# Run it with the project's environment on the PATH (uv sync --frozen, then .venv/bin).
set -eu
cd "$(dirname "$0")/.."

rm -rf src/xipsign/_generated
openapi-python-client generate \
  --path openapi.json \
  --config generator.yaml \
  --meta none \
  --output-path src/xipsign/_generated \
  --fail-on-warning
python scripts/write_document.py
