import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "udi_design.py"
spec = importlib.util.spec_from_file_location("udi_design", SCRIPT)
udi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(udi)

class UdiDesignTests(unittest.TestCase):
    def test_modes_are_complete(self):
        self.assertTrue({"design", "audit", "implement", "critique", "research"}.issubset(udi.MODES))

    def test_topic_routing(self):
        self.assertIn("accessibility", udi.selected_topics("accessible mobile app UI"))
        self.assertIn("frontend", udi.selected_topics("responsive React web app"))
        self.assertIn("behavior", udi.selected_topics("ethical choice architecture"))
        self.assertIn("engineering", udi.selected_topics("TypeScript component API"))
        self.assertIn("architecture", udi.selected_topics("data model reliability"))
        self.assertEqual(udi.selected_topics("journey mapping"), ["journey"])
        self.assertTrue({"interaction", "visual", "accessibility", "research", "content", "frontend"}.issubset(udi.selected_topics("build a developer tool", "design")))
        self.assertEqual(udi.selected_topics("journey mapping", "research"), ["journey"])

    def test_retrieval_is_bounded_and_structured(self):
        rows = udi.retrieve("typography hierarchy", 3)
        self.assertLessEqual(len(rows), 3)
        self.assertTrue(all(len(row) == 3 for row in rows))
        visual_sources = [row[0] for row in udi.retrieve("typography hierarchy", 12)]
        self.assertFalse(any("Thinking_with_Types_Type_level" in source for source in visual_sources))

    @unittest.skipUnless(udi.DB.exists(), "private local book index is not included in clean CI checkouts")
    def test_topic_retrieval_uses_domain_sources(self):
        cases = [
            ("typography and visual hierarchy", "Refactoring_UI"),
            ("accessibility and inclusive design", "A_Web_for_Everyone"),
            ("user interviews and observation", "Observing_the_user_experience"),
            ("React CSS responsive frontend", "CSS_The_Definitive_Guide"),
            ("ethical choice architecture", "Nudge"),
            ("Haskell type system and generics", "Thinking_with_Types"),
            ("TypeScript component API", "Learning_React"),
            ("data architecture and reliability", "Designing_Data_Intensive_Applications"),
        ]
        for query, expected in cases:
            with self.subTest(query=query):
                sources = [row[0] for row in udi.retrieve(query, 12)]
                self.assertTrue(any(expected in source for source in sources), f"{expected} missing for {query}: {sources}")
                if query.startswith("TypeScript"):
                    self.assertIn("Learning_React", sources[0])
                if query.startswith("Haskell"):
                    self.assertIn("Thinking_with_Types", sources[0])

if __name__ == "__main__":
    unittest.main()
