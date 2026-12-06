from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import build_research_review_manifest as manifest


class ResearchReviewManifestTests(unittest.TestCase):
    def test_slug_normalizes_chapter_prefixes_and_printed_page_suffixes(self):
        self.assertEqual(manifest.slug("CH 1 — The Grand Design"), "the-grand-design")
        self.assertEqual(manifest.slug("1. The Grand Design — printed p. 17"), "the-grand-design")
        self.assertEqual(manifest.slug("Chapter 8 — Econs and Humans"), "econs-and-humans")
        self.assertEqual(manifest.slug("CHAPTER 1. Visualizing Value: Aligning from the Outside In"), "visualizing-value-aligning-from-the-outside-in")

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

    def test_regeneration_preserves_existing_human_review_metadata(self):
        entry_id = "a-web-for-everyone-chapter-synthesis-01-chapter-1-a-web-for-everyone"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "existing.csv"
            old = {field: "" for field in manifest.FIELDS}
            old.update({
                "entry_id": entry_id,
                "source_text_review": "text_checked",
                "figure_review": "checked",
                "claim_review": "revise",
                "reviewer": "owner",
                "reviewed_on": "2026-12-06",
                "confidence": "medium",
                "exceptions": "One claim needs a current source",
                "follow_up": "Update the claim and recheck",
            })
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=manifest.FIELDS, lineterminator=chr(10))
                writer.writeheader()
                writer.writerow(old)
            with patch.object(manifest, "OUT", path):
                rows = manifest.build_rows()
        result = next(row for row in rows if row["entry_id"] == entry_id)
        self.assertEqual(result["source_text_review"], "text_checked")
        self.assertEqual(result["figure_review"], "checked")
        self.assertEqual(result["claim_review"], "revise")
        self.assertEqual(result["reviewer"], "owner")
        self.assertEqual(result["reviewed_on"], "2026-12-06")
        self.assertEqual(result["confidence"], "medium")
        self.assertEqual(result["exceptions"], "One claim needs a current source")
        self.assertEqual(result["follow_up"], "Update the claim and recheck")


if __name__ == "__main__":
    unittest.main()
