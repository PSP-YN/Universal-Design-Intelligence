#!/usr/bin/env python3
"""Search UDI's private local PDF/EPUB corpus with source-aware section locators."""
from pathlib import Path
import sqlite3, argparse, re, itertools

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "research" / "udi-knowledge.sqlite3"


def build_query(raw: str, any_terms: bool = False) -> str:
    if not any_terms:
        return raw
    terms = re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)?", raw)
    if not terms:
        raise ValueError("--any needs at least one searchable word")
    return " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)


def fallback_query(raw: str) -> str:
    """Build a labelled partial-match fallback with a minimum term threshold."""
    terms = list(dict.fromkeys(re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)?", raw)))
    if len(terms) < 2:
        raise ValueError("No safe partial-match fallback is possible for a single-term query")
    quoted = ['"' + term.replace('"', '""') + '"' for term in terms]
    threshold = 3 if len(terms) >= 4 else 2
    groups = list(itertools.combinations(quoted, threshold))
    return " OR ".join("(" + " AND ".join(group) + ")" for group in groups)


def _looks_like_backmatter_index(content: str) -> bool:
    """Detect alphabetized index blocks using repeated entry/page-number structure."""
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if len(lines) < 8:
        return False
    entries = sum(
        1 for line in lines
        if re.search(r",\s*\d{1,4}(?:[–-]\d{1,4})?\s*$", line)
        or re.search(r"\bSee also\b", line, re.IGNORECASE)
    )
    return entries >= 5 and entries / len(lines) >= 0.30


def _looks_like_contents_page(content: str) -> bool:
    """Detect TOC pages dominated by headings followed by printed page numbers."""
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if len(lines) < 8:
        return False
    numbered = sum(bool(re.search(r"\s\d{1,4}$", line)) for line in lines)
    return numbered >= 8 and numbered / len(lines) >= 0.45


def search_detailed(query: str, limit: int = 8, source: str = "", allow_fallback: bool = True):
    """Return source-located results and disclose exact or partial matching."""
    if not DB.exists():
        raise FileNotFoundError("Knowledge index missing. Run scripts/build_knowledge_index.py.")
    bounded_limit = max(1, min(int(limit), 100))
    db = sqlite3.connect(DB)
    try:
        def run(match_query: str, mode: str):
            sql = "SELECT source,locator,snippet(passages,2,'[',']',' … ',18),bm25(passages),content FROM passages WHERE passages MATCH ?"
            params = [match_query]
            if source:
                sql += " AND source LIKE ?"
                params.append(f"%{source}%")
            sql += " ORDER BY rank LIMIT ?"
            params.append(min(600, max(bounded_limit * 20, bounded_limit)))
            found = []
            seen = set()
            for book, locator, snippet, score, content in db.execute(sql, params):
                key = (book, locator)
                if key in seen:
                    continue
                seen.add(key)
                if _looks_like_backmatter_index(content) or _looks_like_contents_page(content):
                    continue
                found.append({"source": book, "locator": locator, "snippet": snippet,
                              "match_mode": mode, "bm25": float(score)})
                if len(found) >= bounded_limit:
                    break
            return found

        rows = run(query, "all_terms")
        if rows or not allow_fallback:
            return rows
        try:
            partial = fallback_query(query)
        except ValueError:
            return []
        return run(partial, "partial_terms")
    finally:
        db.close()


def search(query: str, limit: int = 8, source: str = ""):
    """Backward-compatible three-field search results for internal consumers."""
    return [(r["source"], r["locator"], r["snippet"])
            for r in search_detailed(query, limit, source)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="FTS5 query; by default all terms must match. Quote phrases with double quotes.")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--source", default="", help="Restrict results to a book/source filename fragment")
    ap.add_argument("--any", action="store_true", help="Match any individual word in the query instead of requiring all words")
    args = ap.parse_args()
    try:
        query = build_query(args.query, args.any)
        rows = search_detailed(query, args.limit, args.source)
    except (sqlite3.OperationalError, ValueError, FileNotFoundError) as exc:
        raise SystemExit(f"Search failed: {exc}")
    if not rows:
        print("No matching passages.")
    if rows and rows[0]["match_mode"] == "partial_terms":
        print("No all-term match. Showing lower-confidence passages matching the fallback term threshold; verify each source passage before use.")
    for row in rows:
        print(f"\n{row['source']} — locator {row['locator']} [{row['match_mode']}]\n{row['snippet']}")


if __name__ == "__main__":
    main()
