#!/usr/bin/env python3
"""Validate model/parallels/parallels.json (RFC 0011).

Checks the schema-level rules and, with --library, that every passage address
resolves to a unit of the data-library checkout. An address is
{catalog code}-{locator}, where locator is the unit's stored refId without its book prefix
(isaiah-woh stores ISA-6:1; its address is ISA-WOH-6:1).

    python3 scripts/check_parallels.py [--library ../data-library]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "model" / "parallels" / "parallels.json"
TYPES = {"shared-motif", "quotation", "retelling", "allusion", "contrast", "parallel"}
STATUSES = {"proposed", "reviewed", "rejected"}


def library_addresses(lib: Path) -> set[str]:
    out: set[str] = set()
    cat = json.loads((lib / "catalog.json").read_text(encoding="utf-8"))
    for b in cat["books"]:
        code, slug = b.get("code"), b["slug"]
        if not code:
            continue
        files = sorted((lib / slug).glob("chapter-*.json"))
        chapters = [json.loads(f.read_text(encoding="utf-8")) for f in files]
        if not files and (lib / f"{slug}.json").exists():
            chapters = json.loads((lib / f"{slug}.json").read_text(encoding="utf-8")).get("chapters", [])
        for ch in chapters:
            units = ch.get("paragraphs") or [ln for sg in ch.get("segments", []) for ln in sg.get("lines", [])]
            for u in units:
                stored = u.get("refId") or str(u.get("n"))
                if stored.startswith(code + "-"):
                    loc = stored[len(code) + 1:]
                else:
                    m = re.match(r"^[A-Z][A-Z0-9]*(?:-WOH)?-(.+)$", stored)
                    loc = m.group(1) if m else stored
                if ":" not in loc and len(chapters) > 1:
                    loc = f"{ch.get('n')}:{loc}"
                out.add(f"{code}-{loc}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--library", type=Path)
    args = ap.parse_args()
    data = json.loads(FILE.read_text(encoding="utf-8"))
    errors: list[str] = []
    addresses = library_addresses(args.library) if args.library else None
    ids = set()
    for rec in data.get("parallels", []):
        rid = rec.get("id", "?")
        if not re.fullmatch(r"woh-par-\d{4}", rid):
            errors.append(f"{rid}: bad id")
        if rid in ids:
            errors.append(f"{rid}: duplicate id")
        ids.add(rid)
        if rec.get("type") not in TYPES:
            errors.append(f"{rid}: unknown type {rec.get('type')!r}")
        if rec.get("status") not in STATUSES:
            errors.append(f"{rid}: unknown status {rec.get('status')!r}")
        if rec.get("status") == "reviewed" and not rec.get("reviewed"):
            errors.append(f"{rid}: reviewed without a review date")
        for field in ("title", "summary", "differences"):
            if not (rec.get(field) or "").strip():
                errors.append(f"{rid}: missing {field}")
        refs = [p.get("ref") for p in rec.get("passages", [])]
        if len(refs) < 2:
            errors.append(f"{rid}: fewer than two passages")
        if len(set(refs)) != len(refs):
            errors.append(f"{rid}: repeated passage")
        if addresses is not None:
            for r in refs:
                if r not in addresses:
                    errors.append(f"{rid}: {r} is not a library unit")
    for e in errors:
        print("ERROR", e)
    print(f"{len(ids)} parallels, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
