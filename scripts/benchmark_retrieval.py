#!/usr/bin/env python3
"""Run the manually judged UDI retrieval relevance benchmark against the private local index."""
from __future__ import annotations
import argparse, json, math, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.search_knowledge import search_detailed


def matches(row, expected):
    return expected["source_contains"] in row["source"] and expected["locator"] in row["locator"]


def dcg(grades):
    return sum((2 ** grade - 1) / math.log2(rank + 1) for rank, grade in enumerate(grades, 1))


def evaluate(cases, k, search_fn, detailed):
    reports = []
    for case in cases:
        raw_rows = search_fn(case["query"], k)
        if detailed:
            rows = raw_rows
        else:
            rows = [{"source": source, "locator": locator, "snippet": snippet, "match_mode": "all_terms"}
                    for source, locator, snippet in raw_rows]
        grades, ranks = [], []
        for rank, row in enumerate(rows, 1):
            gold = next((g for g in case["expected"] if matches(row, g)), None)
            grade = int(gold["relevance"]) if gold else 0
            grades.append(grade)
            if grade:
                ranks.append(rank)
        ideal = sorted((int(g["relevance"]) for g in case["expected"]), reverse=True)[:k]
        mrr = 1 / ranks[0] if ranks else 0.0
        ndcg = dcg(grades) / dcg(ideal) if ideal and dcg(ideal) else 0.0
        reports.append({
            "id": case["id"], "query": case["query"], "result_count": len(rows),
            "match_mode": rows[0]["match_mode"] if rows else "none",
            f"hit@{k}": bool(ranks), "mrr": round(mrr, 4), f"ndcg@{k}": round(ndcg, 4),
            "relevant_ranks": ranks,
            "results": [{"source": r["source"], "locator": r["locator"], "match_mode": r["match_mode"]} for r in rows],
        })
    n = len(reports)
    summary = {
        "cases": n, f"hit@{k}": round(sum(r[f"hit@{k}"] for r in reports) / n, 4) if n else 0,
        "mrr": round(sum(r["mrr"] for r in reports) / n, 4) if n else 0,
        f"mean_ndcg@{k}": round(sum(r[f"ndcg@{k}"] for r in reports) / n, 4) if n else 0,
        "exact_result_rate": round(sum(r["match_mode"] == "all_terms" for r in reports) / n, 4) if n else 0,
        "fallback_rate": round(sum(r["match_mode"] == "partial_terms" for r in reports) / n, 4) if n else 0,
        "no_result_rate": round(sum(r["match_mode"] == "none" for r in reports) / n, 4) if n else 0,
    }
    return {"summary": summary, "cases": reports}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", type=Path, default=ROOT / "benchmarks" / "retrieval_cases.json")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--baseline-ref", default="HEAD", help="Git ref for the pre-change search implementation")
    args = ap.parse_args()
    spec = json.loads(args.cases.read_text(encoding="utf-8"))
    k = args.limit or int(spec.get("k", 5))
    current = evaluate(spec["cases"], k, search_detailed, True)

    baseline_source = subprocess.check_output(
        ["git", "show", f"{args.baseline_ref}:scripts/search_knowledge.py"],
        cwd=ROOT, text=True,
    )
    namespace = {"__file__": str(ROOT / "scripts" / "search_knowledge.py"), "__name__": "udi_baseline_search"}
    exec(compile(baseline_source, namespace["__file__"], "exec"), namespace)
    namespace["DB"] = ROOT / "research" / "udi-knowledge.sqlite3"
    baseline = evaluate(spec["cases"], k, namespace["search"], False)

    delta = {
        metric: round(current["summary"][metric] - baseline["summary"][metric], 4)
        for metric in (f"hit@{k}", "mrr", f"mean_ndcg@{k}", "no_result_rate")
    }
    print(json.dumps({
        "baseline_ref": args.baseline_ref,
        "baseline": baseline,
        "current": current,
        "current_minus_baseline": delta,
        "interpretation": "Offline retrieval relevance comparison only; gold passages are manually curated and this does not establish project outcome improvement.",
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
