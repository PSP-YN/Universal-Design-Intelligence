#!/usr/bin/env python3
"""Build/check a public, copyright-safe review manifest for the 311 UDI syntheses.

The manifest contains headings and review metadata only; never copies source-book text.
Run: python3 scripts/build_research_review_manifest.py
Check: python3 scripts/build_research_review_manifest.py --check
"""
from __future__ import annotations
import argparse
import csv
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "ledger" / "SYNTHESIS-REVIEW-MANIFEST.csv"
SOURCES = [
    ("A-WEB-FOR-EVERYONE-CHAPTER-SYNTHESIS.md", "A Web for Everyone", 12, "chapter"),
    ("ABOUT-FACE-CHAPTER-SYNTHESIS.md", "About Face", 21, "chapter"),
    ("CONTENT-DESIGN-CHAPTER-SYNTHESIS.md", "Content Design", 10, "chapter"),
    ("CSS-DEFINITIVE-GUIDE-CHAPTER-SYNTHESIS.md", "CSS: The Definitive Guide", 21, "chapter"),
    ("DESIGN-OF-EVERYDAY-THINGS-CHAPTER-SYNTHESIS.md", "The Design of Everyday Things", 7, "chapter"),
    ("DESIGNING-DATA-INTENSIVE-APPLICATIONS-CHAPTER-SYNTHESIS.md", "Designing Data-Intensive Applications", 12, "chapter"),
    ("DESIGNING-USER-INTERFACES-CHAPTER-SYNTHESIS.md", "Designing User Interfaces", 12, "chapter"),
    ("DONT-MAKE-ME-THINK-CHAPTER-SYNTHESIS.md", "Don't Make Me Think, Revisited", 13, "chapter"),
    ("ELEMENTS-OF-TYPOGRAPHIC-STYLE-CHAPTER-SYNTHESIS.md", "The Elements of Typographic Style", 11, "chapter"),
    ("GRID-SYSTEMS-IN-GRAPHIC-DESIGN-CHAPTER-SYNTHESIS.md", "Grid Systems in Graphic Design", 11, "major"),
    ("HTML-CSS-QUICKSTART-CHAPTER-SYNTHESIS.md", "HTML & CSS QuickStart Guide", 17, "chapter"),
    ("INCLUSIVE-DESIGN-DIGITAL-WORLD-CHAPTER-SYNTHESIS.md", "Inclusive Design for a Digital World", 12, "chapter"),
    ("LEAN-UX-CHAPTER-SYNTHESIS.md", "Lean UX", 19, "chapter"),
    ("LEARNING-REACT-CHAPTER-SYNTHESIS.md", "Learning React", 12, "chapter"),
    ("MAKING-AND-BREAKING-THE-GRID-CHAPTER-SYNTHESIS.md", "Making and Breaking the Grid", 17, "making"),
    ("MAPPING-EXPERIENCES-CHAPTER-SYNTHESIS.md", "Mapping Experiences", 14, "chapter"),
    ("NUDGE-FINAL-EDITION-CHAPTER-SYNTHESIS.md", "Nudge: The Final Edition", 15, "chapter"),
    ("OBSERVING-UX-CHAPTER-SYNTHESIS.md", "Observing the User Experience", 19, "chapter"),
    ("REFRACTORING-UI-CHAPTER-NOTES.md", "Refactoring UI", 9, "refactoring"),
    ("STRATEGIC-WRITING-UX-CHAPTER-SYNTHESIS.md", "Strategic Writing for UX", 9, "chapter"),
    ("THINKING-WITH-TYPE-CHAPTER-SYNTHESIS.md", "Thinking with Type", 3, "major"),
    ("THINKING-WITH-TYPES-CHAPTER-SYNTHESIS.md", "Thinking with Types", 15, "chapter"),
    ("THE-MOM-TEST-CHAPTER-NOTES.md", "The Mom Test", 8, "chapter"),
    ("WEB-PERFORMANCE-IN-ACTION-CHAPTER-SYNTHESIS.md", "Web Performance in Action", 12, "chapter"),
]
HEADING = re.compile(r"^(#{2,4})\s+(.+?)\s*$")
CHAPTER = re.compile(r"^(?:Chapter\s+(?:\d+|One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen|Fourteen|Fifteen|Sixteen|Seventeen|Eighteen|Nineteen|Twenty)\b|\d+[.)]\s)", re.I)

def parse_headings(path: Path) -> list[tuple[int, str]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = HEADING.match(line)
        if match:
            rows.append((len(match.group(1)), match.group(2).strip()))
    return rows

def select(headings: list[tuple[int, str]], mode: str) -> list[str]:
    if mode == "chapter":
        return [text for _, text in headings if CHAPTER.match(text)]
    if mode == "major":
        active = False
        result = []
        for level, text in headings:
            if level == 2 and text.casefold() == "major-section synthesis":
                active = True
                continue
            if active and level == 2:
                break
            if active and level == 3:
                result.append(text)
        return result
    if mode == "making":
        result = []
        active_part = False
        for level, text in headings:
            if level == 3 and text.startswith("Introduction"):
                result.append(text)
            elif level == 3 and text.startswith(("Part I", "Part II")):
                active_part = True
            elif level == 2 and text.casefold() not in ("chapter and major-section synthesis",):
                active_part = False
            elif active_part and level == 4:
                result.append(text)
        return result
    if mode == "refactoring":
        return [text for level, text in headings if level == 2 and text not in ("Synthesis and limits", "Chapter/section coverage audit")]
    raise ValueError(mode)


def slug(value: str) -> str:
    value = re.sub(r"^(?:chapter|ch)\s+(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)(?:\s*[.):-]\s*|\s*[—–:-]\s*)", "", value, flags=re.I)
    value = re.sub(r"^\d+[.)]\s*", "", value)
    value = re.sub(r"\s*[—–-]\s*(?:printed p\.|printed pp\.|pdf physical page|pdf physical p\.).*$", "", value, flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")

def load_locator_sections() -> dict[str, list[tuple[str, str]]]:
    register = ROOT / "research" / "notes" / "CHAPTER-LOCATOR-REGISTER.md"
    if not register.is_file():
        return {}
    sections: dict[str, list[tuple[str, str]]] = {}
    current_paths: list[str] = []
    for line in register.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            current_paths = []
            continue
        if line.startswith("- Existing synthesis:"):
            tick = chr(96)
            paths = re.findall(re.escape(tick) + r"(research/notes/[^" + tick + r"]+)" + re.escape(tick), line)
            current_paths = paths
            for path in paths:
                sections[path] = []
            continue
        if line.startswith("  - ") and " — " in line:
            title, locator = line[4:].rsplit(" — ", 1)
            for path in current_paths:
                sections.setdefault(path, []).append((title.strip(), locator.strip()))
    return sections

def locator_for(heading: str, entries: list[tuple[str, str]]) -> tuple[str, str, str]:
    target = slug(heading)
    exact = [(title, loc) for title, loc in entries if slug(title) == target]
    if not exact:
        candidates = [(SequenceMatcher(None, target, slug(title)).ratio(), title, loc) for title, loc in entries]
        candidates = [item for item in candidates if item[0] >= 0.94]
        if candidates:
            candidates.sort(reverse=True)
            if len(candidates) == 1 or candidates[0][0] > candidates[1][0]:
                exact = [(candidates[0][1], candidates[0][2])]
    if not exact:
        return "unknown", "", "No matching locator in generated source register; resolve manually"
    locator = exact[0][1]
    low = locator.casefold()
    if "epub section" in low or "epub nav" in low or "epub spine" in low:
        kind = "epub_spine"
    elif "pdf physical page" in low or "pdf physical p." in low:
        kind = "pdf_physical_page"
    elif "printed p." in low or "toc printed" in low or "printed pp." in low:
        kind = "printed_page"
    else:
        kind = "unknown"
    return kind, locator, "Source-register locator only; source passage and claim review remain open"

def build_rows() -> list[dict[str, str]]:
    rows = []
    errors = []
    locator_sections = load_locator_sections()
    global_locators: dict[str, list[tuple[str, str]]] = {}
    register = ROOT / "research" / "notes" / "CHAPTER-LOCATOR-REGISTER.md"
    if register.is_file():
        for line in register.read_text(encoding="utf-8").splitlines():
            if line.startswith("  - ") and " — " in line:
                title, locator = line[4:].rsplit(" — ", 1)
                global_locators.setdefault(slug(title), []).append((title.strip(), locator.strip()))
    previous = {}
    if OUT.is_file():
        with OUT.open(newline="", encoding="utf-8") as handle:
            previous = {row["entry_id"]: row for row in csv.DictReader(handle)}
    for filename, source, expected, mode in SOURCES:
        path = ROOT / "research" / "notes" / filename
        if not path.is_file():
            errors.append(f"missing synthesis: {path.relative_to(ROOT)}")
            continue
        selected = select(parse_headings(path), mode)
        if len(selected) != expected:
            errors.append(f"{filename}: expected {expected} entries, found {len(selected)}")
        locator_entries = locator_sections.get(str(path.relative_to(ROOT)), [])
        for number, heading in enumerate(selected, 1):
            heading_slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")[:64]
            entry_id = f"{path.stem.lower()}-{number:02d}-{heading_slug}"
            locator_type, locator, evidence_span = locator_for(heading, locator_entries)
            if not locator:
                global_matches = global_locators.get(slug(heading), [])
                if len(global_matches) == 1:
                    locator_type, locator, evidence_span = locator_for(heading, global_matches)
            old = previous.get(entry_id, {})
            rows.append({
                "entry_id": entry_id,
                "source_id": source,
                "synthesis_path": str(path.relative_to(ROOT)),
                "section_heading": heading,
                "locator_type": locator_type,
                "locator": locator,
                # Preserve reviewer-authored evidence notes once a source check begins.
                # Generated locator provenance is only the default for untouched rows.
                "evidence_span": (old.get("evidence_span") or evidence_span)
                    if old.get("source_text_review", "not_started") != "not_started" else evidence_span,
                "source_text_review": old.get("source_text_review", "not_started"),
                "figure_review": old.get("figure_review", "not_started"),
                "claim_review": old.get("claim_review", "not_started"),
                "reviewer": old.get("reviewer", ""),
                "reviewed_on": old.get("reviewed_on", ""),
                "confidence": old.get("confidence", "unknown"),
                "exceptions": old.get("exceptions", ""),
                "follow_up": old.get("follow_up", "Verify source passage and locator; inspect relevant figure; review claims and applicability"),
            })
    if errors:
        raise ValueError("\n".join(errors))
    if len(rows) != 311:
        raise ValueError(f"Expected 311 entries across 24 sources, found {len(rows)}")
    return rows

FIELDS = ["entry_id", "source_id", "synthesis_path", "section_heading", "locator_type", "locator", "evidence_span", "source_text_review", "figure_review", "claim_review", "reviewer", "reviewed_on", "confidence", "exceptions", "follow_up"]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the committed CSV differs from current synthesis headings")
    args = parser.parse_args()
    try:
        rows = build_rows()
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.check:
        if not OUT.is_file():
            print(f"ERROR: missing manifest {OUT.relative_to(ROOT)}")
            return 1
        with OUT.open(newline="", encoding="utf-8") as handle:
            current = list(csv.DictReader(handle))
        if current != rows:
            print("ERROR: manifest is stale; rerun without --check and commit the updated CSV")
            return 1
        print(f"PASS: {len(rows)} review rows across {len(SOURCES)} source works; manifest matches current synthesis headings")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {OUT.relative_to(ROOT)} with {len(rows)} entries across {len(SOURCES)} source works")
    print("All review states remain not_started; file generation does not constitute source verification.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
