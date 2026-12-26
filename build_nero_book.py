#!/usr/bin/env python3
"""Build index.html and nero-book.html from data/items.json + templates/index.template.html."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "items.json"
TEMPLATE_PATH = ROOT / "templates" / "index.template.html"
OUT_INDEX = ROOT / "index.html"
OUT_MIRROR = ROOT / "nero-book.html"


def main() -> None:
    items = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        raise ValueError("data/items.json must be a non-empty JSON array")

    # Prevent </script> inside JSON from prematurely closing the inline script block.
    items_json = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    if "__NERO_ITEMS_JSON__" not in template:
        raise ValueError("Placeholder __NERO_ITEMS_JSON__ missing in template")

    html = template.replace("__NERO_ITEMS_JSON__", items_json, 1)
    OUT_INDEX.write_text(html, encoding="utf-8")
    OUT_MIRROR.write_text(html, encoding="utf-8")

    trylist_count = sum(1 for x in items if x.get("catKey") == "trylist")
    print(
        f"Built {len(items)} items (05 trylist: {trylist_count}) -> "
        f"{OUT_INDEX.name} & {OUT_MIRROR.name} ({OUT_INDEX.stat().st_size} bytes)"
    )


if __name__ == "__main__":
    main()
