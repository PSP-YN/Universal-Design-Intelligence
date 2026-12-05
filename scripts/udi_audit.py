#!/usr/bin/env python3
"""Lightweight, offline UDI HTML hygiene audit. Not a WCAG conformance checker."""
from __future__ import annotations
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.title = ""
        self.in_title = False
        self.h1 = 0
        self.main = 0
        self.images = []
        self.links = []
        self.buttons = []
        self.inputs = []
        self.labels_for = set()
        self.meta = {}
        self.html_lang = None
        self.viewport = False
        self.current_button = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if tag == "html": self.html_lang = a.get("lang")
        if tag == "title": self.in_title = True
        if tag == "h1": self.h1 += 1
        if tag == "main": self.main += 1
        if tag == "img": self.images.append(a)
        if tag == "a": self.links.append(a)
        if tag == "button": self.current_button = {"attrs": a, "text": ""}
        if tag in ("input", "select", "textarea"): self.inputs.append(a)
        if tag == "label" and a.get("for"): self.labels_for.add(a["for"])
        if tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name == "viewport": self.viewport = True
            if name in ("description", "og:title", "og:description"): self.meta[name] = a.get("content", "")
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "button" and self.current_button is not None:
            self.buttons.append(self.current_button)
            self.current_button = None
    def handle_data(self, data):
        if self.in_title: self.title += data.strip()
        if self.current_button is not None: self.current_button["text"] += data.strip()

def audit(path: Path):
    parser = AuditParser()
    try:
        source = path.read_text(encoding="utf-8")
    except Exception as exc:
        return [("ERROR", f"Cannot read file: {exc}")]
    parser.feed(source)
    findings = []
    def check(ok, level, message):
        if not ok: findings.append((level, message))
    check(parser.html_lang, "ERROR", "Missing <html lang> attribute.")
    check(parser.title.strip(), "ERROR", "Missing or empty <title>.")
    check(parser.viewport, "ERROR", "Missing responsive viewport meta tag.")
    check(bool(parser.meta.get("description", "").strip()), "WARN", "Missing meta description.")
    check(parser.h1 == 1, "WARN", f"Expected one primary h1; found {parser.h1}.")
    check(parser.main >= 1, "WARN", "No <main> landmark found.")
    for i, attrs in enumerate(parser.images, 1):
        check("alt" in attrs, "ERROR", f"Image {i} has no alt attribute.")
    for i, attrs in enumerate(parser.links, 1):
        href = attrs.get("href", "").strip()
        check(bool(href), "ERROR", f"Link {i} has no href.")
        if href.startswith("#"):
            target = href[1:]
            check(any(a.get("id") == target for _, a in parser.tags), "WARN", f"Link {i} points to missing id #{target}.")
        if attrs.get("target") == "_blank":
            rel = set(attrs.get("rel", "").lower().split())
            check({"noopener", "noreferrer"}.issubset(rel), "WARN", f"External link {i} with target=_blank should set rel=noopener noreferrer.")
    for i, button in enumerate(parser.buttons, 1):
        check(button["text"].strip() or button["attrs"].get("aria-label"), "ERROR", f"Button {i} has no accessible text/name.")
    ids = {a.get("id") for _, a in parser.tags if a.get("id")}
    for i, attrs in enumerate(parser.inputs, 1):
        if attrs.get("type") in ("hidden", "submit", "button", "reset", "image"): continue
        ident = attrs.get("id")
        labelled = bool(attrs.get("aria-label") or attrs.get("aria-labelledby") or (ident and ident in parser.labels_for))
        check(labelled, "WARN", f"Form control {i} may lack a programmatic label.")
    if not findings: findings.append(("PASS", "No issues found by this limited static audit. Manual and browser testing are still required."))
    return findings

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", type=Path, help="HTML file(s) or director(ies) to scan")
    ap.add_argument("--tokens", type=Path, default=Path(__file__).resolve().parents[1] / "packages/tokens/tokens.json")
    args = ap.parse_args()
    try:
        json.loads(args.tokens.read_text(encoding="utf-8"))
        print(f"PASS tokens JSON: {args.tokens}")
    except Exception as exc:
        print(f"ERROR tokens JSON: {exc}")
        raise SystemExit(2)
    files = []
    for item in args.paths:
        files.extend([item] if item.is_file() else sorted(item.rglob("*.html")))
    if not files:
        print("No HTML files found.")
        raise SystemExit(1)
    errors = 0
    for file in files:
        print(f"\n== {file} ==")
        for level, message in audit(file):
            print(f"{level}: {message}")
            if level == "ERROR": errors += 1
    print(f"\nScanned {len(files)} HTML file(s); {errors} error(s).")
    raise SystemExit(1 if errors else 0)

if __name__ == "__main__":
    main()
