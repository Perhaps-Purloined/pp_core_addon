#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

python3 scripts/validate.py

if command -v check-jsonschema >/dev/null 2>&1; then
  check-jsonschema \
    --schemafile manifests/item/item.schema.json \
    items/*/*.jsonc
else
  echo "check-jsonschema is not installed; install it with:" >&2
  echo "  python3 -m pip install check-jsonschema" >&2
  exit 1
fi
