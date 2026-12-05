import importlib.util
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

SCRIPTS = Path(__file__).resolve().parents[1]

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

extract = load("udi_extract_sources", "extract_sources.py")
indexer = load("udi_build_knowledge_index", "build_knowledge_index.py")

class ResearchIngestionTests(unittest.TestCase):
    def test_epub_spine_preserves_human_readable_section_titles(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.epub"
            with ZipFile(path, "w") as z:
                z.writestr("OEBPS/content.opf", '''<package xmlns="http://www.idpf.org/2007/opf"><manifest>
                  <item id="nav" href="nav.xhtml" properties="nav" media-type="application/xhtml+xml"/>
                  <item id="chapter" href="chapter.xhtml" media-type="application/xhtml+xml"/>
                  </manifest><spine><itemref idref="chapter"/></spine></package>''')
                z.writestr("OEBPS/nav.xhtml", '<html><body><nav><a href="chapter.xhtml">Chapter One: Visual Hierarchy</a></nav></body></html>')
                z.writestr("OEBPS/chapter.xhtml", '<html><body><h1>Visual Hierarchy</h1><p>Readable interfaces organize information.</p></body></html>')
            result = extract.epub_text(path)
            self.assertIn("[EPUB SECTION: Chapter One: Visual Hierarchy | OEBPS/chapter.xhtml]", result)
            self.assertIn("Readable interfaces", result)
            self.assertNotIn("\f", result)
            rows = list(indexer.chunks(result))
            self.assertTrue(rows)
            self.assertTrue(rows[0][0].startswith("EPUB section: Chapter One: Visual Hierarchy"))

    def test_epub_spine_sections_have_separate_locators(self):
        content = "[EPUB SECTION: Chapter A | a.xhtml]\nFirst section\f[EPUB SECTION: Chapter B | b.xhtml]\nSecond section"
        rows = list(indexer.chunks(content))
        self.assertEqual(len(rows), 2)
        self.assertIn("Chapter A", rows[0][0])
        self.assertIn("Chapter B", rows[1][0])

    def test_pdf_pages_keep_numeric_locators(self):
        rows = list(indexer.chunks("first page\fsecond page"))
        self.assertEqual([row[0] for row in rows], ["1", "2"])

if __name__ == "__main__":
    unittest.main()
