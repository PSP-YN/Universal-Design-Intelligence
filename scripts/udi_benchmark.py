#!/usr/bin/env python3
"""Create and score reproducible, human-evaluated UDI benchmark runs."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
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
    blockers = card.get("critical_blockers", [])
    if not isinstance(blockers, list):
        raise ValueError("critical_blockers must be a list")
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


def create_run(case_id: str, model: str, udi_assisted: bool, trial: int) -> Path:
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
    (folder / "scorecard.json").write_text(json.dumps(card, indent=2) + "\n", encoding="utf-8")
    brief = (
        f"# {cases[case_id]['title']}\n\n"
        f"**Model:** {model}\n**UDI-assisted:** {udi_assisted}\n\n"
        f"## Benchmark brief\n\n{cases[case_id]['brief']}\n\n"
        "## Required deliverables\n"
        + "".join(f"- [ ] {item}\n" for item in cases[case_id]["required_deliverables"])
        + "\n## Acceptance tests\n"
        + "".join(f"- [ ] {item}\n" for item in cases[case_id]["acceptance_tests"])
        + "\n## Standard AI instruction\n\nSee [benchmark protocol](../PROTOCOL.md).\n"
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
    rows = []
    for path in paths:
        card_path = path / "scorecard.json" if path.is_dir() else path
        card = json.loads(card_path.read_text(encoding="utf-8"))
        result = card.get("result") or calculate(card)
        rows.append((card.get("model", "unknown"), card.get("case_id", ""), card.get("udi_assisted"), result))
    if len({row[1] for row in rows}) > 1:
        raise ValueError("Compare runs from the same benchmark case only")
    print("| Model | UDI-assisted | Score | Status |")
    print("|---|---:|---:|---|")
    for model, _, assisted, result in rows:
        print(f"| {model} | {assisted} | {result['score_out_of_100']:.1f} | {result['status']} |")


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
    score = sub.add_parser("score", help="Validate and score a completed scorecard")
    score.add_argument("path", type=Path)
    compare = sub.add_parser("compare", help="Compare scored runs from the same case")
    compare.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "new":
            create_run(args.case, args.model, args.udi, args.trial)
        elif args.command == "score":
            score_run(args.path)
        else:
            compare_runs(args.paths)
    except (ValueError, FileExistsError, OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
