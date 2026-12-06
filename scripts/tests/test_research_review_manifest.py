from __future__ import annotations

import unittest

from scripts import build_research_review_manifest as manifest


class ResearchReviewManifestTests(unittest.TestCase):
    def test_slug_normalizes_chapter_prefixes_and_printed_page_suffixes(self):
        self.assertEqual(manifest.slug("CH 1 — The Grand Design"), "the-grand-design")
        self.assertEqual(manifest.slug("1. The Grand Design — printed p. 17"), "the-grand-design")
        self.assertEqual(manifest.slug("Chapter 8 — Econs and Humans"), "econs-and-humans")

    def test_locator_types_are_classified_without_claiming_source_review(self):
        kind, locator, evidence = manifest.locator_for(
            "Chapter 1 — A Web for Everyone",
            [("Chapter 1 — A Web for Everyone", "PDF physical page 20; chapter-opener image checked")],
        )
        self.assertEqual(kind, "pdf_physical_page")
        self.assertIn("physical page 20", locator)
        self.assertIn("review remain open", evidence)

    def test_unmatched_heading_is_not_assigned_a_guessed_locator(self):
        kind, locator, evidence = manifest.locator_for("Chapter 99 — Unknown", [])
        self.assertEqual(kind, "unknown")
        self.assertEqual(locator, "")
        self.assertIn("resolve manually", evidence)


if __name__ == "__main__":
    unittest.main()
