#!/usr/bin/env python3
"""Compare broad non-strict and strict task-matched retrieval on private applied-project cases."""
from __future__ import annotations

import json
from pathlib import Path

import udi_design

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "applied_project_cases.json"
LEGACY_CORE_TOPICS = ["interaction", "visual", "accessibility", "research", "content", "frontend"]


def score(rows, gold):
    matched = []
    used = set()
    for item in gold:
        for index, (source, locator, _excerpt) in enumerate(rows):
            if index in used:
                continue
            if item["source_contains"] in source and item["locator"] == locator:
                matched.append(item)
                used.add(index)
                break
    hits = len(matched)
    return {
        "retrieved": len(rows),
        "relevant_hits": hits,
        "precision_at_returned": round(hits / len(rows), 4) if rows else 0.0,
        "recall_at_gold": round(hits / len(gold), 4) if gold else 0.0,
        "false_positives": len(rows) - hits,
        "matched_gold": [f"{item['source_contains']} | {item['locator']}" for item in matched],
    }


def evaluate_case(case):
    task = case["task"]
    strict_topics = udi_design.selected_topics(task, "audit")
    broad_topics = list(dict.fromkeys(strict_topics + LEGACY_CORE_TOPICS))
    broad_rows = udi_design.retrieve_for_topics(task, 12, broad_topics, strict=False)
    strict_rows = udi_design.retrieve_for_topics(task, 12, strict_topics, strict=True)
    return {
        "project": case["project"],
        "task_id": case["task_id"],
        "strict_topics": strict_topics,
        "broad_non_strict_baseline": score(broad_rows, case["expected_retrieval"]),
        "strict_task_matched": score(strict_rows, case["expected_retrieval"]),
    }


def main() -> int:
    if not udi_design.DB.exists():
        raise SystemExit(f"Private local knowledge index not found: {udi_design.DB}")
    if not CASES.exists():
        raise SystemExit(f"Private applied-project gold set not found: {CASES}")
    data = json.loads(CASES.read_text(encoding="utf-8"))
    cases = [{
        "project": "ProcureProof",
        "task_id": data["task_id"],
        "task": data["task"],
        "expected_retrieval": data["expected_retrieval"],
    }, *data.get("additional_cases", [])]
    report = {
        "evaluation": "small manually judged applied-project retrieval pilot",
        "baseline_definition": "Reconstructed broad non-strict route: current non-strict retriever with the six legacy core design topics force-added. This is not a frozen checkout of the previous implementation.",
        "corpus": str(udi_design.DB),
        "case_count": len(cases),
        "results": [evaluate_case(case) for case in cases],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
