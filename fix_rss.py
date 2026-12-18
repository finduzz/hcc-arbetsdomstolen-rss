#!/usr/bin/env python3
"""Fetch Arbetsdomstolen RSS and normalize RSS 2.0 date fields for readers.

Only public information is processed. No third-party Python dependencies.
"""
from __future__ import annotations

from datetime import datetime, timezone
from email.utils import format_datetime, parsedate_to_datetime
from pathlib import Path
import re
import urllib.request
import xml.etree.ElementTree as ET

SOURCE = "https://arbetsdomstolen.se/rss"
OUTPUT = Path(__file__).parent / "docs" / "feed.xml"
DATE_TAGS = {"pubDate", "lastBuildDate"}


def normalize_date(text: str) -> str:
    value = text.strip()
    # XML entities have already been decoded by ElementTree.
    # RFC 3339-style offsets such as +00:00 are not RSS 2.0 RFC 822-style offsets.
    value = re.sub(r"([+-])(\d{2}):(\d{2})$", r"\1\2\3", value)
    parsed = parsedate_to_datetime(value)
    if parsed is None:
        raise ValueError(f"Unrecognized RSS date: {text!r}")
    if parsed.tzinfo is None:
        raise ValueError(f"RSS date has no timezone: {text!r}")
    return format_datetime(parsed.astimezone(timezone.utc), usegmt=True)


def transform(raw: bytes) -> bytes:
    root = ET.fromstring(raw)
    if root.tag != "rss":
        raise ValueError(f"Expected RSS root, got {root.tag!r}")
    changed = 0
    for element in root.iter():
        if element.tag in DATE_TAGS and element.text and element.text.strip():
            element.text = normalize_date(element.text)
            changed += 1
    if changed == 0:
        raise ValueError("No RSS date fields found; source format may have changed")
    # Preserve Atom and syndication namespace prefixes where possible.
    ET.register_namespace("atom", "http://www.w3.org/2005/Atom")
    ET.register_namespace("sy", "http://purl.org/rss/1.0/modules/syndication/")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main() -> None:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "HCC-Public-RSS-Date-Fixer/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        raw = response.read(5_000_001)
    if len(raw) > 5_000_000:
        raise ValueError("RSS feed exceeded 5 MB safety limit")
    result = transform(raw)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if not OUTPUT.exists() or OUTPUT.read_bytes() != result:
        OUTPUT.write_bytes(result)
        print(f"Updated {OUTPUT} ({len(result)} bytes)")
    else:
        print("No content change")


if __name__ == "__main__":
    main()
