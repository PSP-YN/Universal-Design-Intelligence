import tempfile
import unittest
from pathlib import Path

from scripts.udi_seo_audit import check_file


class SeoAuditTests(unittest.TestCase):
    def write(self, html):
        temp = tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False)
        temp.write(html)
        temp.close()
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return Path(temp.name)

    def test_valid_content_page_passes_basic_hygiene(self):
        path = self.write('<html lang="en"><head><title>Useful product guide</title><meta name="description" content="A sufficiently useful description for this product guide and its intended audience."><link rel="canonical" href="https://example.com/guide"></head><body><h1>Product guide</h1><p>Text</p><a href="/next">Next step</a><img src="/image.png" alt="Diagram of the workflow"></body></html>')
        self.assertEqual(check_file(path, False)[0][0], "PASS")

    def test_missing_image_alt_is_error(self):
        path = self.write('<html lang="en"><head><title>Useful product guide</title></head><body><h1>Guide</h1><img src="x.png"></body></html>')
        self.assertTrue(any(level == "ERROR" and "alt" in message for level, message in check_file(path, False)))

    def test_invalid_canonical_is_error(self):
        path = self.write('<html lang="en"><head><title>Useful product guide</title><link rel="canonical" href="/relative"></head><body><h1>Guide</h1></body></html>')
        self.assertTrue(any(level == "ERROR" and "Canonical" in message for level, message in check_file(path, False)))

    def test_invalid_jsonld_is_error(self):
        path = self.write('<html lang="en"><head><title>Useful product guide</title><script type="application/ld+json">{bad}</script></head><body><h1>Guide</h1></body></html>')
        self.assertTrue(any(level == "ERROR" and "JSON-LD" in message for level, message in check_file(path, False)))

    def test_global_error_fallback_is_skipped(self):
        path = self.write('<html><body>Error</body></html>')
        error_path = path.with_name("_global-error.html")
        path.rename(error_path)
        self.addCleanup(error_path.unlink, missing_ok=True)
        self.assertIn("Skipped Next.js global error", check_file(error_path, True)[0][1])


if __name__ == "__main__":
    unittest.main()
