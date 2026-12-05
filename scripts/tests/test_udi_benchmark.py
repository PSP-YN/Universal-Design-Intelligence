import importlib.util
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch
import hashlib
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
        for item in card["acceptance_tests"]:
            item.update(result="pass", evidence="Verified in test fixture")
        card["udi_assisted"] = False
        card["tool"] = "ChatGPT"
        card["model_version"] = "GPT-6"
        card["udi_revision"] = "test-revision"
        card["environment"] = {"os": "Linux", "browser": "Chromium", "viewport": "1440x900", "time_budget_minutes": 60}
        return card

    def test_udi_run_generates_and_fingerprints_context_pack(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            runs.mkdir()
            context_text = "# UDI Design Context\n\n## Relevant source-synthesis notes\n\n### INTERACTION-CHAPTER-NOTES.md\nSelected research notes\n\n## Relevant private-book evidence\n- **Book — locator 2:** Evidence excerpt\n"
            def fake_run(command, **kwargs):
                if command[1] == "rev-parse":
                    return SimpleNamespace(stdout="abc123\n")
                output_index = command.index("--output") + 1
                Path(command[output_index]).write_text(context_text, encoding="utf-8")
                return SimpleNamespace(stdout="")
            with patch.object(udi, "RUNS", runs), patch.object(udi.subprocess, "run", side_effect=fake_run):
                folder = udi.create_run("saas-dashboard", "Test Model", True, 1, no_profile=True)
            card = json.loads((folder / "scorecard.json").read_text())
            self.assertEqual(card["udi_revision"], "abc123")
            self.assertEqual(card["udi_context_sha256"], hashlib.sha256(context_text.encode()).hexdigest())
            self.assertTrue((folder / "UDI-CONTEXT.md").exists())
            self.assertIn("## Relevant source-synthesis notes", (folder / "UDI-CONTEXT.md").read_text())
            self.assertTrue((folder / "MODEL-PROMPT.md").exists())
            self.assertIn("attach `UDI-CONTEXT.md`", (folder / "BRIEF.md").read_text())

    def test_udi_run_rejects_context_without_research_notes_and_cleans_up(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            runs.mkdir()

            def fake_run(command, **kwargs):
                if command[1] == "rev-parse":
                    return SimpleNamespace(stdout="abc123\n")
                output_index = command.index("--output") + 1
                Path(command[output_index]).write_text(
                    "# UDI Context\n\n## Relevant private-book evidence\n- **Book — locator 2:** Evidence\n",
                    encoding="utf-8",
                )
                return SimpleNamespace(stdout="")

            with patch.object(udi, "RUNS", runs), patch.object(udi.subprocess, "run", side_effect=fake_run):
                with self.assertRaisesRegex(RuntimeError, "research synthesis notes"):
                    udi.create_run("saas-dashboard", "Test Model", True, 1, no_profile=True)
            self.assertEqual(list(runs.iterdir()), [])

    def test_baseline_run_does_not_generate_udi_context(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            runs.mkdir()
            def fake_run(command, **kwargs):
                return SimpleNamespace(stdout="abc123\n")
            with patch.object(udi, "RUNS", runs), patch.object(udi.subprocess, "run", side_effect=fake_run) as mocked:
                folder = udi.create_run("saas-dashboard", "Test Model", False, 1)
            self.assertFalse((folder / "UDI-CONTEXT.md").exists())
            self.assertTrue((folder / "MODEL-PROMPT.md").exists())
            self.assertIn("Do not attach any UDI context", (folder / "BRIEF.md").read_text())
            self.assertEqual(mocked.call_count, 1)
            card = json.loads((folder / "scorecard.json").read_text())
            self.assertEqual(card["udi_context_sha256"], "")

    def test_baseline_and_udi_runs_receive_identical_model_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            runs.mkdir()
            def fake_run(command, **kwargs):
                if command[1] == "rev-parse":
                    return SimpleNamespace(stdout="abc123\n")
                output_index = command.index("--output") + 1
                Path(command[output_index]).write_text("# Context\n## Relevant source-synthesis notes\n\n### INTERACTION-CHAPTER-NOTES.md\nSelected notes\n\n## Relevant private-book evidence\n- **Book — locator 2:** Evidence\n", encoding="utf-8")
                return SimpleNamespace(stdout="")
            with patch.object(udi, "RUNS", runs), patch.object(udi.subprocess, "run", side_effect=fake_run):
                baseline = udi.create_run("saas-dashboard", "Test Model", False, 1)
                assisted = udi.create_run("saas-dashboard", "Test Model", True, 1)
            self.assertEqual((baseline / "MODEL-PROMPT.md").read_bytes(), (assisted / "MODEL-PROMPT.md").read_bytes())

    def test_udi_assisted_score_requires_context_fingerprint(self):
        card = self.complete_card()
        card["udi_assisted"] = True
        with self.assertRaisesRegex(ValueError, "SHA-256 context fingerprint"):
            udi.calculate(card)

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

    def test_acceptance_test_list_must_match_case_definition(self):
        card = self.complete_card()
        card["acceptance_tests"].pop()
        with self.assertRaisesRegex(ValueError, "exactly 6 case-defined tests"):
            udi.calculate(card)

    def test_acceptance_test_text_cannot_be_replaced(self):
        card = self.complete_card()
        card["acceptance_tests"][0]["test"] = "Different test"
        with self.assertRaisesRegex(ValueError, "does not match the case definition"):
            udi.calculate(card)

    def test_trial_must_be_positive_integer(self):
        card = self.complete_card()
        card["trial"] = 0
        with self.assertRaisesRegex(ValueError, "positive integer"):
            udi.calculate(card)

    def test_not_run_acceptance_test_blocks_scoring(self):
        card = self.complete_card()
        card["acceptance_tests"][0].update(result="not-run", evidence="Not tested")
        with self.assertRaisesRegex(ValueError, "not-run is not scoreable"):
            udi.calculate(card)

    def test_acceptance_test_requires_evidence(self):
        card = self.complete_card()
        card["acceptance_tests"][0]["evidence"] = ""
        with self.assertRaisesRegex(ValueError, "evidence is required"):
            udi.calculate(card)

    def test_not_applicable_acceptance_test_requires_reason(self):
        card = self.complete_card()
        card["acceptance_tests"][0].update(result="not-applicable", reason="", evidence="Reviewed")
        with self.assertRaisesRegex(ValueError, "not-applicable requires reason"):
            udi.calculate(card)

    def test_compare_rejects_unpaired_conditions(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for index in range(2):
                folder = Path(tmp) / str(index)
                folder.mkdir()
                card = self.complete_card()
                card["udi_assisted"] = False
                (folder / "scorecard.json").write_text(json.dumps(card))
                paths.append(folder)
            with self.assertRaisesRegex(ValueError, "exactly one baseline"):
                udi.compare_runs(paths)

    def test_compare_recalculates_results_and_reports_paired_delta(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for index, assisted in enumerate((False, True)):
                folder = Path(tmp) / str(index)
                folder.mkdir()
                card = self.complete_card()
                card["udi_assisted"] = assisted
                if assisted:
                    card["udi_context_sha256"] = "a" * 64
                card["result"] = {"score_out_of_100": 99, "status": "STRONG_IN_SCOPE"}
                for item in card["scores"].values():
                    item["score"] = 2 if assisted else 1
                (folder / "scorecard.json").write_text(json.dumps(card))
                paths.append(folder)
            output = StringIO()
            with redirect_stdout(output):
                udi.compare_runs(paths)
            self.assertIn("UDI minus baseline): +25.0 points", output.getvalue())
            self.assertNotIn("99.0", output.getvalue())

    def test_aggregate_reports_paired_median_and_range(self):
        with tempfile.TemporaryDirectory() as tmp:
            baseline_paths, udi_paths = [], []
            for trial, baseline_score, udi_score in ((1, 1, 2), (2, 2, 3), (3, 3, 4)):
                for assisted, score, collection in ((False, baseline_score, baseline_paths), (True, udi_score, udi_paths)):
                    folder = Path(tmp) / f"{trial}-{assisted}"
                    folder.mkdir()
                    card = self.complete_card()
                    card["trial"] = trial
                    card["udi_assisted"] = assisted
                    if assisted:
                        card["udi_context_sha256"] = "a" * 64
                    for item in card["scores"].values():
                        item["score"] = score
                    (folder / "scorecard.json").write_text(json.dumps(card))
                    collection.append(folder)
            output = StringIO()
            with redirect_stdout(output):
                summary = udi.aggregate_runs(baseline_paths, udi_paths)
            self.assertEqual(summary["trial_count"], 3)
            self.assertEqual(summary["paired_delta_median"], 25.0)
            self.assertEqual(summary["paired_delta_range"], [25.0, 25.0])

    def test_aggregate_rejects_mismatched_trial_sets(self):
        with tempfile.TemporaryDirectory() as tmp:
            baseline_paths, udi_paths = [], []
            for trial, assisted, collection in ((1, False, baseline_paths), (2, True, udi_paths)):
                folder = Path(tmp) / str(trial)
                folder.mkdir()
                card = self.complete_card()
                card["trial"] = trial
                card["udi_assisted"] = assisted
                if assisted:
                    card["udi_context_sha256"] = "a" * 64
                (folder / "scorecard.json").write_text(json.dumps(card))
                collection.append(folder)
            with self.assertRaisesRegex(ValueError, "same trial numbers"):
                udi.aggregate_runs(baseline_paths, udi_paths)

    def test_compare_rejects_environment_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for index, assisted in enumerate((False, True)):
                folder = Path(tmp) / str(index)
                folder.mkdir()
                card = self.complete_card()
                card["udi_assisted"] = assisted
                if assisted:
                    card["udi_context_sha256"] = "a" * 64
                    card["environment"]["viewport"] = "390x844"
                (folder / "scorecard.json").write_text(json.dumps(card))
                paths.append(folder)
            with self.assertRaisesRegex(ValueError, "identical environment"):
                udi.compare_runs(paths)

    def test_compare_rejects_different_trials(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for index, assisted in enumerate((False, True)):
                folder = Path(tmp) / str(index)
                folder.mkdir()
                card = self.complete_card()
                card["udi_assisted"] = assisted
                if assisted:
                    card["udi_context_sha256"] = "a" * 64
                card["trial"] = index + 1
                (folder / "scorecard.json").write_text(json.dumps(card))
                paths.append(folder)
            with self.assertRaisesRegex(ValueError, "same trial number"):
                udi.compare_runs(paths)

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
