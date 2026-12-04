#!/usr/bin/env python3
"""Fetch the keyboard collection's catalog and write _data/keyboards.json.

The Keyboards page is built from that file. It is the same catalog.json the
KeyMagic app's Browse Keyboards window reads, from
https://github.com/thantthet/keymagic-keyboards. Run it by hand or from the
"Update release and keyboard data" workflow:

    python3 tools/fetch_keyboards.py
"""

import json
import sys
import urllib.request
from pathlib import Path

CATALOG = "https://raw.githubusercontent.com/thantthet/keymagic-keyboards/master/catalog.json"
OUT = Path(__file__).resolve().parent.parent / "_data" / "keyboards.json"


def main():
    request = urllib.request.Request(CATALOG, headers={"User-Agent": "keymagic.net"})
    with urllib.request.urlopen(request, timeout=30) as response:
        catalog = json.load(response)

    if catalog.get("format") != 1:
        sys.exit(f"Unknown catalog format: {catalog.get('format')!r}")

    languages = catalog.get("languages", {})
    keyboards = catalog.get("keyboards", [])
    for keyboard in keyboards:
        for field in ("id", "name", "url", "languages"):
            if not keyboard.get(field):
                sys.exit(f"Keyboard {keyboard.get('id')!r} has no {field}")

    # Group keyboards under their first language, in the catalog's language
    # order, so the page needs no grouping logic of its own.
    groups = []
    for code, names in languages.items():
        members = [k for k in keyboards if k["languages"][0] == code]
        if members:
            groups.append({"code": code, "en": names.get("en", code),
                           "my": names.get("my") or names.get("en", code),
                           "keyboards": members})
    unknown = [k["id"] for k in keyboards if k["languages"][0] not in languages]
    if unknown:
        sys.exit(f"Keyboards with an unknown language: {', '.join(unknown)}")

    data = {"commit": catalog.get("commit"), "count": len(keyboards), "languages": groups}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {len(keyboards)} keyboards in {len(groups)} languages to {OUT}")


if __name__ == "__main__":
    main()
