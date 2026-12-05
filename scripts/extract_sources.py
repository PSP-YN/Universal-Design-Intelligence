#!/usr/bin/env python3
"""Extract PDF/EPUB text into a local, git-ignored research corpus."""
from pathlib import Path
from zipfile import ZipFile
from html.parser import HTMLParser
from urllib.parse import unquote
import subprocess, json, xml.etree.ElementTree as ET, posixpath

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "extracted"
OCR = OUT / "The_Design_of_Everyday_Things_OCR.txt"

class LinkTitles(HTMLParser):
    def __init__(self):
        super().__init__(); self.current=None; self.parts=[]; self.mapping={}
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            href = dict(attrs).get("href")
            if href: self.current = [unquote(href.split("#", 1)[0]), []]
    def handle_data(self, data):
        if self.current is not None: self.current[1].append(data)
    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.current is not None:
            href, parts = self.current
            title = " ".join(" ".join(parts).split())
            if href and title: self.mapping[href] = title
            self.current = None

class PlainText(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in ("script","style","head"): self.skip += 1
        if tag in ("p","div","br","h1","h2","h3","li"): self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in ("script","style","head") and self.skip: self.skip -= 1
        if tag in ("p","div","br","h1","h2","h3","li"): self.parts.append("\n")
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)

def epub_text(path):
    chunks=[]
    with ZipFile(path) as z:
        names=set(z.namelist()); opf=next((n for n in names if n.endswith(".opf")),None)
        ordered=[]
        if opf:
            tree=ET.fromstring(z.read(opf))
            ns={"opf":"http://www.idpf.org/2007/opf"}
            manifest_items=tree.findall(".//opf:manifest/opf:item",ns)
            manifest={x.attrib.get("id"):x.attrib.get("href") for x in manifest_items}
            spine=tree.find(".//opf:spine",ns)
            if spine is not None:
                base=posixpath.dirname(opf)
                for item in spine.findall("opf:itemref",ns):
                    href=manifest.get(item.attrib.get("idref"))
                    if href: ordered.append(posixpath.normpath(posixpath.join(base,href)))
        if not ordered: ordered=sorted(n for n in names if n.lower().endswith((".xhtml",".html",".htm")))
        if not opf: manifest_items=[]; base=""
        titles = {}
        for item in manifest_items:
            href = item.attrib.get("href", "")
            resolved = posixpath.normpath(posixpath.join(base, href))
            if "nav" in item.attrib.get("properties", "").split() and resolved in names:
                parser = LinkTitles(); parser.feed(z.read(resolved).decode("utf-8", "replace"))
                titles.update({posixpath.normpath(posixpath.join(base, k)): v for k, v in parser.mapping.items()})
            if item.attrib.get("media-type") == "application/x-dtbncx+xml":
                ncx_path = resolved
                if ncx_path in names:
                    ncx = ET.fromstring(z.read(ncx_path))
                    for point in ncx.iter():
                        if point.tag.rsplit("}", 1)[-1] != "navPoint": continue
                        labels = [" ".join((x.text or "").split()) for x in point.iter() if x.tag.rsplit("}", 1)[-1] == "text" and (x.text or "").strip()]
                        content = next((x for x in point.iter() if x.tag.rsplit("}", 1)[-1] == "content"), None)
                        if labels and content is not None:
                            src = content.attrib.get("src", "").split("#", 1)[0]
                            title = next((label for label in labels if not label.isdigit()), labels[-1])
                            if src:
                                key = posixpath.normpath(posixpath.join(base, unquote(src)))
                                if key not in titles:
                                    titles[key] = title
        for name in ordered:
            if name not in names: continue
            parser=PlainText()
            parser.feed(z.read(name).decode("utf-8","replace"))
            body = "".join(parser.parts).strip()
            if body:
                heading_lines = [line.strip() for line in body.splitlines() if line.strip()]
                heading = " ".join(heading_lines[:2]) if heading_lines else ""
                title = titles.get(name, "")
                if not title or title.isdigit() or len(title) < 3:
                    title = heading or posixpath.basename(name)
                chunks.append(f"[EPUB SECTION: {title} | {name}]\n{body}")
    return "\f".join(chunks)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    inventory=[]
    for path in sorted(ROOT.iterdir()):
        if path.suffix.lower() == ".pdf":
            target=OUT/(path.stem+".txt")
            subprocess.run(["pdftotext","-layout",str(path),str(target)],check=True,stderr=subprocess.DEVNULL)
            text=target.read_text(errors="replace")
            if len(text.strip()) < 1000 and OCR.exists():
                text=OCR.read_text(errors="replace")
                target=OCR
            inventory.append({"source":path.name,"format":"PDF","text_file":str(target.relative_to(ROOT)),"characters":len(text),"words":len(text.split()),"extraction":"OCR" if target==OCR else "pdftotext"})
        elif path.suffix.lower() == ".epub":
            target=OUT/(path.stem+".txt"); text=epub_text(path); target.write_text(text)
            inventory.append({"source":path.name,"format":"EPUB","text_file":str(target.relative_to(ROOT)),"characters":len(text),"words":len(text.split()),"extraction":"EPUB spine"})
    (OUT/"inventory.json").write_text(json.dumps(inventory,indent=2))
    (OUT/"inventory.txt").write_text("\n".join(f'{x["format"]} | {x["source"]} | {x["words"]} words | {x["text_file"]}' for x in inventory)+"\n")
    print(f"Extracted {len(inventory)} source documents; {sum(x['words'] for x in inventory):,} words indexed for local research.")
if __name__ == "__main__": main()
