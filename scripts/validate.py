#!/usr/bin/env python3
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ITEM_SCHEMA = ROOT / "manifests/item/item.schema.json"
COMPATIBILITY = ROOT / "manifests/compatibility.json"
SCHEMA_REFERENCE = "../../manifests/item/item.schema.json"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


if not ITEM_SCHEMA.is_file():
    raise SystemExit(
        "the item schema is missing; clone with --recurse-submodules"
    )

compatibility = load(COMPATIBILITY)
if compatibility.get("schema") != 1:
    raise SystemExit("the pinned manifest collection has an unsupported schema")

manifest_path = ROOT / "manifest.jsonc"
manifest = load(manifest_path)
expected_format = compatibility["manifests"]["addon"]["format_version"]
if manifest["format_version"] != expected_format:
    raise SystemExit(
        f"{manifest_path.relative_to(ROOT)} uses add-on format "
        f"{manifest['format_version']}; the pinned collection expects "
        f"{expected_format}"
    )

item_files = sorted((ROOT / "items").glob("*/*.jsonc"))
if not item_files:
    raise SystemExit("no item definitions found")

for path in item_files:
    contents = path.read_text(encoding="utf-8")
    match = re.search(r'^\s*"\$schema"\s*:\s*"([^"]+)"', contents, re.MULTILINE)
    reference = match.group(1) if match else None
    if reference != SCHEMA_REFERENCE:
        raise SystemExit(
            f"{path.relative_to(ROOT)} must use $schema {SCHEMA_REFERENCE!r}, "
            f"found {reference!r}"
        )

print(f"validated {len(item_files)} core item files against the pinned schema")
