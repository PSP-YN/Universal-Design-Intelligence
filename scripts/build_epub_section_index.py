#!/usr/bin/env python3
"""Generate a chapter/section locator index for EPUB sources in the private corpus."""
from pathlib import Path
import json, sqlite3

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "research" / "udi-knowledge.sqlite3"
INVENTORY = ROOT / "research" / "extracted" / "inventory.json"
OUTPUT = ROOT / "local" / "EPUB-SECTION-INDEX.md"

def main():
    if not DB.exists() or not INVENTORY.exists():
        raise SystemExit("Missing private corpus. Run extract_sources.py and build_knowledge_index.py first.")
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    db = sqlite3.connect(DB)
    lines = ["# EPUB Section Index", "", "Generated from the private local EPUB corpus. Section identifiers preserve the EPUB spine and navigation labels where available. These are locators, not printed page numbers.", ""]
    for item in inventory:
        if item["format"] != "EPUB":
            continue
        rows = db.execute("SELECT DISTINCT locator FROM passages WHERE source = ? ORDER BY locator", (item["source"],)).fetchall()
        lines += [f"## {Path(item['source']).stem}", ""]
        for (locator,) in rows:
            lines.append(f"- `{locator}`")
        lines.append("")
    db.close()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
