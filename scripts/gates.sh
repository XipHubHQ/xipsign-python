#!/bin/sh
# The repository's gate, which its test workflow runs before the specs, on each pull request and each
# push to main: the SDK as openapi.json generates it, formatted, linted, typechecked and built, and
# the built package's metadata read. Run it with the project's environment on the PATH (uv sync
# --frozen, then .venv/bin).
set -eu
cd "$(dirname "$0")/.."

sh scripts/install-hooks.sh

sh scripts/generate.sh
generated=$(git status --porcelain -- src/xipsign/_generated src/xipsign/_document.py)
if [ -n "$generated" ]; then
  echo "The SDK differs from what openapi.json generates: run scripts/generate.sh and commit it." >&2
  echo "$generated" >&2
  exit 1
fi

ruff format --check .
ruff check .
mypy
rm -rf dist
uv build --out-dir dist
python scripts/check_metadata.py dist
echo "Gates: GREEN"
