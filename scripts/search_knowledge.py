#!/usr/bin/env python3
"""Search UDI's private local PDF/EPUB corpus with source-aware section locators."""
from pathlib import Path
import sqlite3, argparse, re

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "research" / "udi-knowledge.sqlite3"

def build_query(raw: str, any_terms: bool = False) -> str:
    if not any_terms:
        return raw
    terms = re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)?", raw)
    if not terms:
        raise ValueError("--any needs at least one searchable word")
    return " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)

def search(query: str, limit: int = 8, source: str = ""):
    if not DB.exists():
        raise FileNotFoundError("Knowledge index missing. Run scripts/build_knowledge_index.py.")
    db = sqlite3.connect(DB)
    try:
        sql = "SELECT source,locator,snippet(passages,2,'[',']',' … ',18) FROM passages WHERE passages MATCH ?"
        params = [query]
        if source:
            sql += " AND source LIKE ?"
            params.append(f"%{source}%")
        sql += " ORDER BY rank LIMIT ?"
        params.append(max(1, min(int(limit), 100)))
        return db.execute(sql, params).fetchall()
    finally:
        db.close()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="FTS5 query; by default all terms must match. Quote phrases with double quotes.")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--source", default="", help="Restrict results to a book/source filename fragment")
    ap.add_argument("--any", action="store_true", help="Match any individual word in the query instead of requiring all words")
    args = ap.parse_args()
    try:
        query = build_query(args.query, args.any)
        rows = search(query, args.limit, args.source)
    except (sqlite3.OperationalError, ValueError, FileNotFoundError) as exc:
        raise SystemExit(f"Search failed: {exc}")
    if not rows:
        print("No matching passages.")
    for source, locator, snippet in rows:
        print(f"\n{source} — locator {locator}\n{snippet}")

if __name__ == "__main__":
    main()
