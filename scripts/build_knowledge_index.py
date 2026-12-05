#!/usr/bin/env python3
"""Build a local SQLite FTS5 index over extracted book text."""
from pathlib import Path
import sqlite3, re, json, sys

ROOT=Path(__file__).resolve().parents[1]
CORPUS=ROOT/"research"/"extracted"
DB=ROOT/"research"/"udi-knowledge.sqlite3"
CHUNK=2200
OVERLAP=250

def chunks(text):
    # PDF text is page-delimited by form feeds. EPUB has no stable page numbers.
    pages=text.split("\f")
    for page_no,page in enumerate(pages,1):
        marker = re.search(r"\[EPUB SECTION: ([^\]]+)\]", page)
        locator = f"EPUB section: {marker.group(1)}" if marker else str(page_no)
        page=re.sub(r"[ \t]+"," ",page)
        page=re.sub(r"\n{3,}","\n\n",page).strip()
        if not page: continue
        start=0
        while start<len(page):
            end=min(start+CHUNK,len(page))
            if end<len(page):
                boundary=max(page.rfind(". ",start,end),page.rfind("\n",start,end),page.rfind(" ",start,end))
                if boundary>start+CHUNK//2: end=boundary+1
            yield locator,page[start:end].strip()
            if end>=len(page): break
            start=max(start+1,end-OVERLAP)

def main():
    inv_path=CORPUS/"inventory.json"
    if not inv_path.exists():
        print("Run scripts/extract_sources.py first.",file=sys.stderr); return 2
    inventory=json.loads(inv_path.read_text())
    db=sqlite3.connect(DB)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE IF NOT EXISTS sources(id INTEGER PRIMARY KEY, source TEXT UNIQUE, format TEXT, text_file TEXT, words INTEGER)")
    db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS passages USING fts5(source UNINDEXED, locator UNINDEXED, content, tokenize='unicode61')")
    db.execute("DELETE FROM passages"); db.execute("DELETE FROM sources")
    total=0
    for item in inventory:
        p=ROOT/item["text_file"]
        if not p.exists(): continue
        text=p.read_text(errors="replace")
        db.execute("INSERT INTO sources(source,format,text_file,words) VALUES(?,?,?,?)",(item["source"],item["format"],item["text_file"],item["words"]))
        for locator,part in chunks(text):
            db.execute("INSERT INTO passages(source,locator,content) VALUES(?,?,?)",(item["source"],str(locator),part))
            total+=1
    db.commit(); db.close()
    print(f"Built {DB.relative_to(ROOT)} with {len(inventory)} sources and {total:,} searchable passages.")
    return 0
if __name__=="__main__": raise SystemExit(main())
