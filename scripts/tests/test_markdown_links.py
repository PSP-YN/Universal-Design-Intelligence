from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts import audit_markdown_links as audit


class MarkdownLinkAuditTests(unittest.TestCase):
    def test_heading_slug_matches_github_style_basics(self):
        self.assertEqual(audit.slug("Current state — 2026-12-06"), "current-state-2026-12-06")
        self.assertEqual(audit.slug("A **bold** heading!"), "a-bold-heading")

    def test_visible_lines_ignore_fenced_code(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            fence = chr(96) * 3
            path.write_text(
                "# Visible heading\n[valid](guide.md)\n" + fence + "md\n[not-a-link](missing.md)\n# Not a heading\n" + fence + "\n",
                encoding="utf-8",
            )
            lines = audit.visible_lines(path)
        self.assertIn("# Visible heading", lines)
        self.assertIn("[valid](guide.md)", lines)
        self.assertNotIn("[not-a-link](missing.md)", lines)
        self.assertNotIn("# Not a heading", lines)

    def test_heading_and_html_ids_are_collected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_text("# A heading\n<div id=\"custom-anchor\"></div>\n", encoding="utf-8")
            result = audit.anchors(path)
        self.assertIn("a-heading", result)
        self.assertIn("custom-anchor", result)

    def test_inline_and_image_links_are_parsed(self):
        line = "[guide](docs/guide.md) ![preview](images/preview.png)"
        matches = list(audit.LINK.finditer(line))
        self.assertEqual([m.group(2) for m in matches], ["docs/guide.md", "images/preview.png"])


if __name__ == "__main__":
    unittest.main()
