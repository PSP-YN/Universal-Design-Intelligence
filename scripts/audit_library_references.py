#!/usr/bin/env python3
"""Validate local Markdown references in the public source register.

Run: python3 scripts/audit_library_references.py
This checks repository paths only; it cannot inspect private source files or verify claims.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "research/ledger/SOURCE-REGISTER.md"
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

def main() -> int:
    if not REGISTER.is_file():
        print("ERROR: source register is missing")
        return 2
    content = REGISTER.read_text(encoding="utf-8")
    errors: list[str] = []
    targets: set[str] = set()
    for raw in LINK.findall(content):
        if raw.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = raw.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (REGISTER.parent / target).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            errors.append(f"link escapes repository: {raw}")
            continue
        targets.add(target)
        if not resolved.exists():
            errors.append(f"missing target: {raw}")
    notes = ROOT / "research/notes"
    for required in ("CHAPTER-SYNTHESIS-COVERAGE.md", "OPERATIONAL-DESIGN-PRINCIPLES.md"):
        if not (notes / required).is_file():
            errors.append(f"missing required note: research/notes/{required}")
    print("UDI source-register link audit")
    print(f"Unique local targets checked: {len(targets)}")
    print(f"Errors: {len(errors)}")
    for error in errors:
        print("ERROR:", error)
    print("LIMITATION: repository links only; no private source, page, figure or claim verification.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
