import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "udi_benchmark.py"
SPEC = importlib.util.spec_from_file_location("udi_benchmark", SCRIPT)
udi = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(udi)


class BenchmarkTests(unittest.TestCase):
    def complete_card(self):
        case = udi.load_cases()["cases"][0]
        card = udi.make_scorecard(case, "Test Model", "test-run")
        for item in card["scores"].values():
            item.update(score=3, evidence="Observed and recorded", confidence="medium")
        return card

    def test_scorecard_records_trial_number(self):
        case = udi.load_cases()["cases"][0]
        card = udi.make_scorecard(case, "Test Model", "test-run", 3)
        self.assertEqual(card["trial"], 3)

    def test_weighted_score_is_75(self):
        result = udi.calculate(self.complete_card())
        self.assertEqual(result["score_out_of_100"], 75.0)
        self.assertEqual(result["status"], "MIXED")

    def test_na_requires_reason_and_renormalizes(self):
        card = self.complete_card()
        card["scores"]["performance_resilience"].update(score="N/A", na_reason="No runtime artifact supplied")
        result = udi.calculate(card)
        self.assertEqual(result["score_out_of_100"], 75.0)
        self.assertEqual(result["active_weight"], 95)

    def test_evidence_is_required(self):
        card = self.complete_card()
        card["scores"]["accessibility_inclusion"]["evidence"] = ""
        with self.assertRaisesRegex(ValueError, "evidence is required"):
            udi.calculate(card)

    def test_critical_blocker_overrides_score(self):
        card = self.complete_card()
        card["critical_blockers"] = ["Keyboard cannot reach submit action"]
        result = udi.calculate(card)
        self.assertEqual(result["score_out_of_100"], 75.0)
        self.assertEqual(result["status"], "BLOCKED")

    def test_score_out_of_range_rejected(self):
        card = self.complete_card()
        card["scores"]["task_success_product_clarity"]["score"] = 5
        with self.assertRaisesRegex(ValueError, "0–4"):
            udi.calculate(card)

    def test_unknown_dimensions_rejected(self):
        card = self.complete_card()
        card["scores"]["visual_magic"] = {"score": 4, "evidence": "looks cool"}
        with self.assertRaisesRegex(ValueError, "dimensions mismatch"):
            udi.calculate(card)


if __name__ == "__main__":
    unittest.main()
