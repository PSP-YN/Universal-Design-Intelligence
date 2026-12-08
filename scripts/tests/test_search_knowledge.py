import importlib.util
import unittest
import sqlite3
import tempfile
from unittest.mock import patch
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "search_knowledge.py"
spec = importlib.util.spec_from_file_location("udi_search_knowledge", SCRIPT)
searcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(searcher)


class SearchKnowledgeTests(unittest.TestCase):
    def test_default_query_preserves_phrase_and_and_semantics(self):
        self.assertEqual(searcher.build_query('"visual hierarchy" typography'), '"visual hierarchy" typography')

    def test_any_query_expands_terms_to_or(self):
        self.assertEqual(searcher.build_query("keyboard focus screen reader", True),
                         '"keyboard" OR "focus" OR "screen" OR "reader"')

    def test_any_query_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            searcher.build_query("---", True)

    def test_partial_fallback_requires_two_or_three_terms_by_query_length(self):
        self.assertEqual(searcher.fallback_query("offline sync recovery"),
                         '("offline" AND "sync") OR ("offline" AND "recovery") OR ("sync" AND "recovery")')
        four_term = searcher.fallback_query("keyboard focus screen reader")
        self.assertIn('"keyboard" AND "focus" AND "screen"', four_term)
        self.assertNotIn('"keyboard" AND "focus" AND "screen" AND "reader"', four_term)
        with self.assertRaises(ValueError):
            searcher.fallback_query("offline")

    def test_index_and_contents_classifiers(self):
        index_text = """focus indicator, 77
keyboard interaction, 75–78
language levels, 131
line spacing, 118–119
lists, 113
plain language, 130–139
screen readers, 60–62
visual cues, 154"""
        toc_text = """Design content for easy comprehension 114
Use color contrast to separate foreground 115
Use visual and semantic space 117
Provide enough space between lines of text 118
Use clean typography 119
Who Is Responsible for Clean Presentation? 120
WCAG 2.0 and Clean Presentation 120
Summary 122"""
        prose = "Keyboard focus indicators must remain visible when users navigate with a keyboard. A clear indicator helps people understand which control is active."
        self.assertTrue(searcher._looks_like_backmatter_index(index_text))
        self.assertTrue(searcher._looks_like_contents_page(toc_text))
        self.assertFalse(searcher._looks_like_backmatter_index(prose))
        self.assertFalse(searcher._looks_like_contents_page(prose))

    def test_search_falls_back_only_after_no_all_term_match_and_labels_it(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3") as tmp:
            db = sqlite3.connect(tmp.name)
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            db.execute("INSERT INTO passages VALUES('Accessibility Book','42','Keyboard focus screen navigation remains visible for assistive technology')")
            db.execute("INSERT INTO passages VALUES('Typography Book','18','Line height supports readable paragraphs')")
            db.commit(); db.close()
            with patch.object(searcher, "DB", Path(tmp.name)):
                rows = searcher.search_detailed("keyboard focus screen reader", 5)
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["source"], "Accessibility Book")
                self.assertEqual(rows[0]["match_mode"], "partial_terms")
                exact = searcher.search_detailed('"keyboard" "focus"', 5)
                self.assertEqual(exact[0]["match_mode"], "all_terms")

    def test_search_skips_index_and_contents_pages(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3") as tmp:
            db = sqlite3.connect(tmp.name)
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            db.execute("INSERT INTO passages VALUES('Book','279',?)", ("focus indicator, 77\nkeyboard interaction, 75–78\nlanguage levels, 131\nline spacing, 118–119\nlists, 113\nplain language, 130–139\nscreen readers, 60–62\nvisual cues, 154",))
            db.execute("INSERT INTO passages VALUES('Book','13',?)", ("Design content for easy comprehension 114\nUse color contrast to separate foreground 115\nUse visual and semantic space 117\nProvide enough space between lines of text 118\nUse clean typography 119\nWho Is Responsible for Clean Presentation? 120\nWCAG 2.0 and Clean Presentation 120\nSummary 122",))
            db.execute("INSERT INTO passages VALUES('Book','77','Keyboard focus indicator stays visible during navigation for users who cannot use a pointer.')")
            db.commit(); db.close()
            with patch.object(searcher, "DB", Path(tmp.name)):
                rows = searcher.search_detailed("keyboard focus indicator", 5, allow_fallback=False)
                self.assertEqual([row["locator"] for row in rows], ["77"])

    def test_partial_fallback_respects_source_filter_and_deduplicates_locators(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3") as tmp:
            db = sqlite3.connect(tmp.name)
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            db.executemany("INSERT INTO passages VALUES(?,?,?)", [
                ("Book A", "10", "Keyboard focus screen visible"),
                ("Book A", "10", "Keyboard focus screen indicator visible"),
                ("Book B", "11", "Keyboard navigation focus screen visible"),
            ])
            db.commit(); db.close()
            with patch.object(searcher, "DB", Path(tmp.name)):
                rows = searcher.search_detailed("keyboard focus screen reader", 5, "Book A")
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["source"], "Book A")

    @unittest.skipUnless(searcher.DB.exists(), "private local index is not included in clean CI")
    def test_source_filter_returns_only_matching_book(self):
        rows = searcher.search('"feedback"', 5, "About_Face")
        self.assertTrue(rows)
        self.assertTrue(all("About_Face" in row[0] for row in rows))


if __name__ == "__main__":
    unittest.main()
