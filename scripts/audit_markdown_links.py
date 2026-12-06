#!/usr/bin/env python3
"""Check repository-relative Markdown links and local heading anchors.

This is a structural check only. It does not validate external URLs or semantic correctness.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
HTML_ID = re.compile(r'\bid=["\']([^"\']+)["\']')

def slug(text: str) -> str:
    text = re.sub("[" + re.escape(chr(96)) + r"*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text.strip())

def visible_lines(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    output = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in lines:
        match = re.match(r"^\s*(" + chr(96) + r"{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            output.append(line)
    return output

def anchors(path: Path) -> set[str]:
    result = set()
    for line in visible_lines(path):
        h = HEADING.match(line)
        if h:
            result.add(slug(h.group(1)))
        result.update(HTML_ID.findall(line))
    return result

def main() -> int:
    excluded = {".git", "node_modules", ".next", ".venv", ".venv-udi-mcp", ".pnpm-store", ".pytest_cache", "__pycache__", "dist", "coverage"}
    files = sorted(p for p in ROOT.rglob("*.md") if not any(part in excluded for part in p.parts))
    errors: list[str] = []
    checked = 0
    anchor_cache: dict[Path, set[str]] = {}
    for source in files:
        for line_no, line in enumerate(visible_lines(source), 1):
            for match in LINK.finditer(line):
                raw = unquote(match.group(1) or match.group(2) or "").strip()
                if not raw:
                    continue
                if raw.startswith("#"):
                    checked += 1
                    anchor = raw[1:]
                    known = anchor_cache.setdefault(source, anchors(source))
                    if anchor and anchor not in known:
                        errors.append(f"{source.relative_to(ROOT)}:{line_no}: missing anchor #{anchor}")
                    continue
                if raw.startswith(("https://", "http://", "mailto:", "tel:", "data:")):
                    continue
                parsed = urlsplit(raw)
                if parsed.scheme or parsed.netloc:
                    continue
                target_text = parsed.path
                target = (source.parent / target_text).resolve() if target_text else source.resolve()
                checked += 1
                try:
                    target.relative_to(ROOT)
                except ValueError:
                    errors.append(f"{source.relative_to(ROOT)}:{line_no}: link escapes repository: {raw}")
                    continue
                if not target.exists():
                    errors.append(f"{source.relative_to(ROOT)}:{line_no}: missing target: {raw}")
                    continue
                if parsed.fragment and target.suffix.lower() == ".md":
                    known = anchor_cache.setdefault(target, anchors(target))
                    if parsed.fragment not in known:
                        errors.append(f"{source.relative_to(ROOT)}:{line_no}: missing anchor in {raw}")
    print("UDI Markdown link audit")
    print(f"Markdown files scanned: {len(files)}")
    print(f"Local links checked: {checked}")
    print(f"Errors: {len(errors)}")
    for error in errors:
        print("ERROR:", error)
    print("LIMITATION: checks local paths and heading anchors; external URLs and semantic link quality are not tested.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
