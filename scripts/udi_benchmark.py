#!/usr/bin/env python3
"""Create and score reproducible, human-evaluated UDI benchmark runs."""
from __future__ import annotations

import argparse
import json
import re
import sys
import hashlib
import shutil
import subprocess
from datetime import date
from statistics import median
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "cases.json"
RUNS = ROOT / "benchmarks" / "runs"
WEIGHTS = {
    "task_success_product_clarity": 20,
    "information_architecture_comprehension": 15,
    "interaction_feedback": 15,
    "accessibility_inclusion": 15,
    "visual_hierarchy_brand_craft": 10,
    "responsive_input_adaptation": 10,
    "performance_resilience": 5,
    "trust_privacy_safety": 5,
    "consistency_maintainability": 5,
}
STANDARD_AI_INSTRUCTION = """Work on the supplied benchmark case. First inspect the existing project and identify its stack and constraints. Then design and implement the required experience, not merely a visual mockup. Preserve working behavior. Use semantic HTML and accessible interaction patterns. Implement the stated states and acceptance tests. Use realistic clearly-labelled sample data. Do not fabricate evidence, testimonials, metrics, integrations or backend behavior. Run the available checks, fix failures, and report exactly what passed, failed, was not tested, and remains incomplete. Do not claim user testing or production readiness without evidence. Document setup, architecture, assumptions and limitations."""

LABELS = {
    "task_success_product_clarity": "Task success and product clarity",
    "information_architecture_comprehension": "Information architecture and comprehension",
    "interaction_feedback": "Interaction and feedback",
    "accessibility_inclusion": "Accessibility and inclusion",
    "visual_hierarchy_brand_craft": "Visual hierarchy and brand craft",
    "responsive_input_adaptation": "Responsive and input adaptation",
    "performance_resilience": "Performance and resilience",
    "trust_privacy_safety": "Trust, privacy and safety",
    "consistency_maintainability": "System consistency and maintainability",
}


def load_cases() -> dict[str, Any]:
    return json.loads(CASES.read_text(encoding="utf-8"))


def slug(value: str) -> str:
    result = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip()).strip("-.").lower()
    if not result:
        raise ValueError("Model name must contain letters or numbers")
    return result[:48]


def make_scorecard(case: dict[str, Any], model: str, run_id: str, trial: int = 1) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "run_id": run_id,
        "trial": trial,
        "case_id": case["id"],
        "case_title": case["title"],
        "model": model,
        "date": date.today().isoformat(),
        "tool": "",
        "model_version": "",
        "udi_assisted": None,
        "udi_revision": "",
        "udi_context_sha256": "",
        "project_commit": "",
        "environment": {"os": "", "browser": "", "viewport": "", "time_budget_minutes": None},
        "scores": {
            key: {"score": None, "evidence": "", "confidence": "low", "na_reason": ""}
            for key in WEIGHTS
        },
        "acceptance_tests": [
            {"test": test, "result": "not-run", "evidence": ""}
            for test in case["acceptance_tests"]
        ],
        "critical_blockers": [],
        "artifacts": [],
        "reviewer_notes": "",
    }


def calculate(card: dict[str, Any]) -> dict[str, Any]:
    scores = card.get("scores")
    if not isinstance(scores, dict):
        raise ValueError("scores must be an object")
    unknown = set(scores) - set(WEIGHTS)
    missing = set(WEIGHTS) - set(scores)
    if unknown or missing:
        raise ValueError(f"Score dimensions mismatch; missing={sorted(missing)}, unknown={sorted(unknown)}")

    weighted = 0.0
    active_weight = 0
    for key, weight in WEIGHTS.items():
        item = scores[key]
        if not isinstance(item, dict):
            raise ValueError(f"{key} must be an object")
        value = item.get("score")
        if value is None:
            raise ValueError(f"{key}: score is missing (use 0–4 or N/A)")
        if item.get("confidence") not in {"low", "medium", "high"}:
            raise ValueError(f"{key}: confidence must be low, medium or high")
        if value == "N/A":
            if not str(item.get("na_reason", "")).strip():
                raise ValueError(f"{key}: N/A requires na_reason")
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 4:
            raise ValueError(f"{key}: score must be numeric 0–4 or N/A")
        if not str(item.get("evidence", "")).strip():
            raise ValueError(f"{key}: evidence is required")
        weighted += (float(value) / 4.0) * weight
        active_weight += weight

    if active_weight == 0:
        raise ValueError("At least one dimension must be scored")
    score = round(weighted / active_weight * 100, 1)
    case_map = {case["id"]: case for case in load_cases()["cases"]}
    case_id = card.get("case_id")
    if case_id not in case_map:
        raise ValueError(f"Unknown benchmark case_id: {case_id}")
    expected_tests = case_map[case_id]["acceptance_tests"]
    acceptance = card.get("acceptance_tests")
    if not isinstance(acceptance, list) or len(acceptance) != len(expected_tests):
        raise ValueError(f"acceptance_tests must contain exactly {len(expected_tests)} case-defined tests")
    for index, (item, expected_test) in enumerate(zip(acceptance, expected_tests), start=1):
        if not isinstance(item, dict):
            raise ValueError(f"acceptance test {index} must be an object")
        if item.get("test") != expected_test:
            raise ValueError(f"acceptance test {index} does not match the case definition")
        if item.get("result") not in {"pass", "fail", "not-applicable"}:
            raise ValueError(f"acceptance test {index}: result must be pass, fail or not-applicable; not-run is not scoreable")
        if not str(item.get("evidence", "")).strip():
            raise ValueError(f"acceptance test {index}: evidence is required")
        if item.get("result") == "not-applicable" and not str(item.get("reason", "")).strip():
            raise ValueError(f"acceptance test {index}: not-applicable requires reason")

    if not isinstance(card.get("udi_assisted"), bool):
        raise ValueError("udi_assisted must be true or false")
    trial = card.get("trial", 1)
    if isinstance(trial, bool) or not isinstance(trial, int) or trial < 1:
        raise ValueError("trial must be a positive integer")
    for field in ("tool", "model_version", "udi_revision"):
        if not str(card.get(field, "")).strip():
            raise ValueError(f"{field} is required for a scoreable benchmark run")
    environment = card.get("environment")
    if not isinstance(environment, dict):
        raise ValueError("environment must be an object")
    for field in ("os", "browser", "viewport"):
        if not str(environment.get(field, "")).strip():
            raise ValueError(f"environment.{field} is required")
    budget = environment.get("time_budget_minutes")
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) or budget <= 0:
        raise ValueError("environment.time_budget_minutes must be a positive number")
    context_hash = str(card.get("udi_context_sha256", ""))
    if card["udi_assisted"] and not re.fullmatch(r"[0-9a-f]{64}", context_hash):
        raise ValueError("UDI-assisted scorecards require a valid SHA-256 context fingerprint")
    if not card["udi_assisted"] and context_hash:
        raise ValueError("Baseline scorecards must not contain a UDI context fingerprint")
    blockers = card.get("critical_blockers", [])
    if not isinstance(blockers, list) or any(not isinstance(item, str) or not item.strip() for item in blockers):
        raise ValueError("critical_blockers must be a list of non-empty descriptions")
    if blockers:
        status = "BLOCKED"
    elif score >= 90:
        status = "STRONG_IN_SCOPE"
    elif score >= 80:
        status = "GOOD"
    elif score >= 70:
        status = "MIXED"
    else:
        status = "NEEDS_REPAIR"
    return {
        "score_out_of_100": score,
        "active_weight": active_weight,
        "status": status,
        "critical_blocker_count": len(blockers),
        "interpretation": "Provisional human evaluation; not a scientific or universal model score.",
    }


def create_run(case_id: str, model: str, udi_assisted: bool, trial: int, platform: str = "", project: str = "", no_profile: bool = False, context_limit: int = 12) -> Path:
    cases = {case["id"]: case for case in load_cases()["cases"]}
    if case_id not in cases:
        raise ValueError(f"Unknown case '{case_id}'. Available: {', '.join(sorted(cases))}")
    if trial < 1:
        raise ValueError("Trial number must be at least 1")
    model_slug = slug(model)
    run_id = f"{date.today().isoformat()}-{case_id}-{model_slug}-{'udi' if udi_assisted else 'baseline'}-trial-{trial:02d}"
    folder = RUNS / run_id
    if folder.exists():
        raise FileExistsError(f"Run already exists: {folder}")
    folder.mkdir(parents=True)
    card = make_scorecard(cases[case_id], model, run_id, trial)
    card["udi_assisted"] = udi_assisted
    try:
        revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
        card["udi_revision"] = revision
        if udi_assisted:
            resolved_platform = platform or ("mobile" if cases[case_id]["category"] == "mobile-web" else "web")
            context_path = folder / "UDI-CONTEXT.md"
            command = [sys.executable, str(ROOT / "scripts" / "udi_design.py"), "design", cases[case_id]["brief"], "--project", project or cases[case_id]["title"], "--platform", resolved_platform, "--limit", str(max(1, min(context_limit, 20))), "--output", str(context_path)]
            if no_profile:
                command.append("--no-profile")
            subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True)
            context_bytes = context_path.read_bytes()
            context_text = context_bytes.decode("utf-8")
            if "## Relevant private-book evidence" not in context_text or "- **" not in context_text:
                raise RuntimeError("UDI context contains no retrieved private-book evidence; rebuild/check the local knowledge index")
            if "## Relevant source-synthesis notes" not in context_text:
                raise RuntimeError("UDI context contains no task-specific research synthesis notes; check the committed research notes and topic routing")
            card["udi_context_sha256"] = hashlib.sha256(context_bytes).hexdigest()
    except (OSError, subprocess.CalledProcessError, RuntimeError) as exc:
        shutil.rmtree(folder, ignore_errors=True)
        raise RuntimeError(f"Could not prepare benchmark run/context: {exc}") from exc
    (folder / "scorecard.json").write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
    case = cases[case_id]
    model_prompt = (
        f"# Benchmark task: {case['title']}\n\n"
        f"## Task\n\n{case['brief']}\n\n"
        "## Required deliverables\n"
        + "".join(f"- {item}\n" for item in case["required_deliverables"])
        + "\n## Acceptance tests\n"
        + "".join(f"- {item}\n" for item in case["acceptance_tests"])
        + "\n## Standard AI instruction\n\n"
        + STANDARD_AI_INSTRUCTION + "\n"
    )
    (folder / "MODEL-PROMPT.md").write_text(model_prompt, encoding="utf-8")
    brief = (
        f"# Benchmark run: {case['title']}\n\n"
        f"**Model:** {model}\n**UDI-assisted:** {udi_assisted}\n**Trial:** {trial}\n\n"
        "## Run instructions\n\n"
        "Use `MODEL-PROMPT.md` as the exact task prompt. Keep time, tool permissions, project snapshot and iteration budget identical across paired runs.\n"
        + ("For this UDI-assisted run, also attach `UDI-CONTEXT.md`. Do not provide this file during baseline runs.\n" if udi_assisted else "Do not attach any UDI context to this baseline run.\n")
        + "\n## Evidence capture\n\n"
        "Store the implementation/repository reference, screenshots, test logs and reviewer evidence with this run. Remove credentials and private data. Complete `scorecard.json` before scoring.\n"
        "\nSee [benchmark protocol](../PROTOCOL.md) for fairness and evaluation rules.\n"
    )
    (folder / "BRIEF.md").write_text(brief, encoding="utf-8")
    print(f"Created benchmark run: {folder}")
    print(f"Complete scorecard: {folder / 'scorecard.json'}")
    return folder


def score_run(path: Path) -> dict[str, Any]:
    card_path = path / "scorecard.json" if path.is_dir() else path
    card = json.loads(card_path.read_text(encoding="utf-8"))
    result = calculate(card)
    card["result"] = result
    card_path.write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run_id": card.get("run_id"), **result}, indent=2))
    return result


def compare_runs(paths: list[Path]) -> None:
    if len(paths) != 2:
        raise ValueError("Compare exactly one baseline run with one UDI-assisted run")
    rows = []
    for path in paths:
        card_path = path / "scorecard.json" if path.is_dir() else path
        card = json.loads(card_path.read_text(encoding="utf-8"))
        result = calculate(card)
        rows.append((card.get("model", "unknown"), card.get("case_id", ""), card.get("udi_assisted"), card.get("trial", 1), result))
    if rows[0][1] != rows[1][1]:
        raise ValueError("Compare runs from the same benchmark case only")
    if rows[0][0].strip().casefold() != rows[1][0].strip().casefold():
        raise ValueError("Paired runs must use the same model name/version")
    if rows[0][3] != rows[1][3]:
        raise ValueError("Paired runs must use the same trial number")
    cards = []
    for path in paths:
        card_path = path / "scorecard.json" if path.is_dir() else path
        cards.append(json.loads(card_path.read_text(encoding="utf-8")))
    for field in ("tool", "model_version", "udi_revision", "environment", "project_commit"):
        if cards[0].get(field) != cards[1].get(field):
            raise ValueError(f"Paired runs must use identical {field} metadata")
    if {rows[0][2], rows[1][2]} != {False, True}:
        raise ValueError("Pair must contain exactly one baseline and one UDI-assisted run")
    print("| Condition | Score | Status |")
    print("|---|---:|---|")
    for model, _, assisted, trial, result in rows:
        condition = "UDI-assisted" if assisted else "Baseline"
        print(f"| {condition} | {result['score_out_of_100']:.1f} | {result['status']} |")
    delta = rows[1][4]["score_out_of_100"] - rows[0][4]["score_out_of_100"] if rows[0][2] is False else rows[0][4]["score_out_of_100"] - rows[1][4]["score_out_of_100"]
    print(f"\nPaired score difference (UDI minus baseline): {delta:+.1f} points; model: {rows[0][0]}; trial: {rows[0][3]}")
    print("This is one human-reviewed pair, not a general model-performance claim.")



def aggregate_runs(baseline_paths: list[Path], udi_paths: list[Path]) -> dict[str, Any]:
    if not baseline_paths or len(baseline_paths) != len(udi_paths):
        raise ValueError("Provide equal non-zero numbers of baseline and UDI-assisted runs")

    def load_group(paths: list[Path], expected_assisted: bool) -> dict[int, tuple[dict[str, Any], dict[str, Any]]]:
        group: dict[int, tuple[dict[str, Any], dict[str, Any]]] = {}
        for path in paths:
            card_path = path / "scorecard.json" if path.is_dir() else path
            card = json.loads(card_path.read_text(encoding="utf-8"))
            if card.get("udi_assisted") is not expected_assisted:
                condition = "UDI-assisted" if expected_assisted else "baseline"
                raise ValueError(f"{card_path}: expected a {condition} run")
            result = calculate(card)
            trial = card.get("trial", 1)
            if isinstance(trial, bool) or not isinstance(trial, int) or trial < 1:
                raise ValueError(f"{card_path}: invalid trial number")
            if trial in group:
                raise ValueError(f"Duplicate trial number {trial} in comparison group")
            group[trial] = (card, result)
        return group

    baseline = load_group(baseline_paths, False)
    assisted = load_group(udi_paths, True)
    if set(baseline) != set(assisted):
        raise ValueError("Baseline and UDI-assisted groups must contain the same trial numbers")
    all_cards = [entry[0] for group in (baseline, assisted) for entry in group.values()]
    cases = {card.get("case_id") for card in all_cards}
    models = {str(card.get("model", "")).strip().casefold() for card in all_cards}
    if len(cases) != 1:
        raise ValueError("All aggregate runs must use the same benchmark case")
    if len(models) != 1 or not next(iter(models)):
        raise ValueError("All aggregate runs must use the same model name/version")
    metadata = {(card.get("tool"), card.get("model_version"), card.get("udi_revision"), json.dumps(card.get("environment"), sort_keys=True), card.get("project_commit")) for card in all_cards}
    if len(metadata) != 1:
        raise ValueError("All aggregate runs must use identical tool, version, UDI revision, environment and project commit metadata")

    trials = sorted(baseline)
    baseline_scores = [baseline[t][1]["score_out_of_100"] for t in trials]
    udi_scores = [assisted[t][1]["score_out_of_100"] for t in trials]
    deltas = [assisted[t][1]["score_out_of_100"] - baseline[t][1]["score_out_of_100"] for t in trials]
    summary = {
        "case_id": next(iter(cases)),
        "model": all_cards[0].get("model"),
        "trial_count": len(trials),
        "trial_numbers": trials,
        "baseline_median": median(baseline_scores),
        "baseline_range": [min(baseline_scores), max(baseline_scores)],
        "udi_median": median(udi_scores),
        "udi_range": [min(udi_scores), max(udi_scores)],
        "paired_delta_median": median(deltas),
        "paired_delta_range": [min(deltas), max(deltas)],
        "interpretation": "Descriptive human-evaluated results for these paired trials only; not a universal model claim.",
    }
    print(json.dumps(summary, indent=2))
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="Create a benchmark run folder and scorecard")
    new.add_argument("--case", required=True)
    new.add_argument("--model", required=True)
    group = new.add_mutually_exclusive_group(required=True)
    group.add_argument("--udi", action="store_true")
    group.add_argument("--baseline", action="store_true")
    new.add_argument("--trial", type=int, default=1, help="Repeat number for this case/model/condition (default: 1)")
    new.add_argument("--platform", default="", help="Override inferred platform for UDI context generation")
    new.add_argument("--project", default="", help="Project/repository name included in UDI context")
    new.add_argument("--no-profile", action="store_true", help="Exclude the local owner-preferences profile from UDI context")
    new.add_argument("--context-limit", type=int, default=12, help="Maximum private-book excerpts in UDI context (1-20)")
    score = sub.add_parser("score", help="Validate and score a completed scorecard")
    score.add_argument("path", type=Path)
    compare = sub.add_parser("compare", help="Compare scored runs from the same case")
    compare.add_argument("paths", nargs="+", type=Path)
    aggregate = sub.add_parser("aggregate", help="Summarize repeated paired baseline/UDI trials")
    aggregate.add_argument("--baseline", nargs="+", required=True, type=Path)
    aggregate.add_argument("--udi", nargs="+", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.command == "new":
            create_run(args.case, args.model, args.udi, args.trial, args.platform, args.project, args.no_profile, args.context_limit)
        elif args.command == "score":
            score_run(args.path)
        elif args.command == "compare":
            compare_runs(args.paths)
        else:
            aggregate_runs(args.baseline, args.udi)
    except (ValueError, FileExistsError, OSError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
