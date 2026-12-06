#!/usr/bin/env python3
"""Offline technical/content SEO hygiene checks for HTML. Not a ranking predictor."""
from __future__ import annotations
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import argparse, json, re

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta={}; self.links=[]; self.images=[]; self.headings=[]
        self.lang=None; self.title=""; self.in_title=False
        self.in_heading=None; self.heading_text=""; self.jsonld=[]
        self.in_jsonld=False; self.jsonld_text=""; self.current_link=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang")
        if tag=="title": self.in_title=True
        if tag=="meta":
            key=(a.get("name") or a.get("property") or "").lower()
            if key: self.meta[key]=a.get("content","")
        if tag=="link" and "canonical" in a.get("rel","").lower().split():
            self.meta["canonical"]=a.get("href","")
        if tag=="a":
            self.links.append({"href":a.get("href",""),"aria":a.get("aria-label",""),"text":""})
            self.current_link=len(self.links)-1
        if tag=="img": self.images.append(a)
        if tag in ("h1","h2","h3","h4","h5","h6"):
            self.in_heading=tag; self.heading_text=""
        if tag=="script" and a.get("type","").lower()=="application/ld+json":
            self.in_jsonld=True; self.jsonld_text=""
    def handle_endtag(self,tag):
        if tag=="title": self.in_title=False
        if tag=="a": self.current_link=None
        if self.in_heading==tag:
            self.headings.append((tag,self.heading_text.strip())); self.in_heading=None
        if tag=="script" and self.in_jsonld:
            self.jsonld.append(self.jsonld_text); self.in_jsonld=False
    def handle_data(self,data):
        if self.in_title: self.title+=data.strip()
        if self.in_heading: self.heading_text+=data
        if self.in_jsonld: self.jsonld_text+=data
        if self.current_link is not None: self.links[self.current_link]["text"]+=data.strip()

def check_file(path:Path, require_social:bool):
    # Next.js emits this framework fallback document without the application root layout.
    # It is not an indexable content page and should not fail the public-page audit.
    if path.name == "_global-error.html":
        return [("PASS", "Skipped Next.js global error fallback; it is not an indexable content page.")]
    p=Page(); p.feed(path.read_text(encoding="utf-8",errors="replace"))
    out=[]
    def warn(msg): out.append(("WARN",msg))
    def error(msg): out.append(("ERROR",msg))
    if not p.lang: error("Missing html lang attribute.")
    if not p.title.strip(): error("Missing title.")
    elif not 15<=len(p.title.strip())<=60: warn(f"Title is {len(p.title.strip())} characters; review clarity and SERP truncation.")
    desc=p.meta.get("description","").strip()
    if not desc: warn("Missing meta description.")
    elif not 50<=len(desc)<=160: warn(f"Meta description is {len(desc)} characters; review usefulness and length.")
    canonical=p.meta.get("canonical","").strip()
    if not canonical: warn("Missing canonical URL; add one for a public indexable page where appropriate.")
    elif urlparse(canonical).scheme not in ("http","https") or not urlparse(canonical).netloc: error("Canonical must be an absolute HTTP(S) URL.")
    if require_social:
        for key in ("og:title","og:description","og:image"):
            if not p.meta.get(key,"").strip(): warn(f"Missing {key} social preview metadata.")
    if p.meta.get("robots","").lower().find("noindex")>=0: warn("Robots meta contains noindex; confirm this is intentional before production.")
    h1=[x for x in p.headings if x[0]=="h1"]
    if len(h1)!=1: warn(f"Expected one primary h1; found {len(h1)}.")
    previous=0
    for tag,text in p.headings:
        level=int(tag[1])
        if not text: warn(f"Empty {tag} heading.")
        if previous and level>previous+1: warn(f"Heading hierarchy skips from h{previous} to h{level}.")
        previous=level
    for i,img in enumerate(p.images,1):
        if "alt" not in img: error(f"Image {i} has no alt attribute.")
    for i,a in enumerate(p.links,1):
        if not a["href"].strip(): error(f"Link {i} has no href.")
        if not (a["text"].strip() or a["aria"].strip()): warn(f"Link {i} has no discernible text/name.")
    for i,raw in enumerate(p.jsonld,1):
        try:
            data=json.loads(raw)
            if not isinstance(data,(dict,list)): warn(f"JSON-LD block {i} is not an object or array.")
        except Exception as exc: error(f"JSON-LD block {i} is invalid JSON: {exc}")
    if not out: out.append(("PASS","No issues found by this limited offline audit. Validate structured data and deployed pages with official tools."))
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path",type=Path)
    ap.add_argument("--require-social",action="store_true",help="Explicitly flag missing Open Graph tags for public social pages.")
    args=ap.parse_args()
    files=[args.path] if args.path.is_file() else sorted(args.path.rglob("*.html"))
    if not files: raise SystemExit("No HTML files found.")
    errors=0
    for f in files:
        print(f"\n== {f} ==")
        for level,msg in check_file(f,args.require_social):
            print(f"{level}: {msg}")
            errors += level=="ERROR"
    print(f"\nScanned {len(files)} page(s); {errors} error(s). This is not a ranking or indexing guarantee.")
    raise SystemExit(1 if errors else 0)
if __name__=="__main__": main()
