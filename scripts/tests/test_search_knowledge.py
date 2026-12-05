import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "search_knowledge.py"
spec = importlib.util.spec_from_file_location("udi_search_knowledge", SCRIPT)
searcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(searcher)

class SearchKnowledgeTests(unittest.TestCase):
    def test_default_query_preserves_phrase_and_and_semantics(self):
        self.assertEqual(searcher.build_query('"visual hierarchy" typography'), '"visual hierarchy" typography')

    def test_any_query_expands_terms_to_or(self):
        self.assertEqual(searcher.build_query("keyboard focus screen reader", True), '"keyboard" OR "focus" OR "screen" OR "reader"')

    def test_any_query_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            searcher.build_query("---", True)

    @unittest.skipUnless(searcher.DB.exists(), "private local index is not included in clean CI")
    def test_source_filter_returns_only_matching_book(self):
        rows = searcher.search('"feedback"', 5, "About_Face")
        self.assertTrue(rows)
        self.assertTrue(all("About_Face" in row[0] for row in rows))

if __name__ == "__main__":
    unittest.main()
