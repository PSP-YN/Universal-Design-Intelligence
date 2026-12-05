#!/usr/bin/env python3
"""Search the local UDI source corpus: python scripts/search_knowledge.py 'keyboard accessibility'."""
from pathlib import Path
import sqlite3, argparse
ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/"research"/"udi-knowledge.sqlite3"
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("query",help="FTS5 query; quote phrases with double quotes")
    ap.add_argument("--limit",type=int,default=8)
    args=ap.parse_args()
    if not DB.exists(): raise SystemExit("Knowledge index missing. Run scripts/build_knowledge_index.py.")
    db=sqlite3.connect(DB)
    try:
        rows=db.execute("SELECT source,locator,snippet(passages,2,'[',']',' … ',18) FROM passages WHERE passages MATCH ? ORDER BY rank LIMIT ?",(args.query,args.limit)).fetchall()
    except sqlite3.OperationalError as exc: raise SystemExit(f"Search syntax error: {exc}")
    if not rows: print("No matching passages.")
    for source,locator,snippet in rows:
        print(f"\n{source} — page/section locator {locator}\n{snippet}")
if __name__=="__main__": main()
