#!/usr/bin/env python3
"""Extract PDF/EPUB text into a local, git-ignored research corpus."""
from pathlib import Path
from zipfile import ZipFile
from html.parser import HTMLParser
import subprocess, json, xml.etree.ElementTree as ET, posixpath

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "extracted"
OCR = OUT / "The_Design_of_Everyday_Things_OCR.txt"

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
            manifest={x.attrib.get("id"):x.attrib.get("href") for x in tree.findall(".//opf:manifest/opf:item",ns)}
            spine=tree.find(".//opf:spine",ns)
            if spine is not None:
                base=posixpath.dirname(opf)
                for item in spine.findall("opf:itemref",ns):
                    href=manifest.get(item.attrib.get("idref"))
                    if href: ordered.append(posixpath.normpath(posixpath.join(base,href)))
        if not ordered: ordered=sorted(n for n in names if n.lower().endswith((".xhtml",".html",".htm")))
        for name in ordered:
            if name not in names: continue
            parser=PlainText()
            parser.feed(z.read(name).decode("utf-8","replace"))
            chunks.append("".join(parser.parts))
    return "\n".join(chunks)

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
