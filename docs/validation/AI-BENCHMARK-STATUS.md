# AI Benchmark Execution Status

The benchmark framework and rubric are implemented in `scripts/udi_benchmark.py`, `benchmarks/PROTOCOL.md`, `benchmarks/cases.json`, and `docs/design-intelligence/UI-UX-EVALUATION-RUBRIC.md`.

## What is validated

- The benchmark CLI creates paired baseline and UDI-assisted run folders.
- UDI-assisted runs include a bounded, source-grounded context pack and SHA-256 fingerprint.
- Scorecards require the same model/version, tool, project snapshot, UDI revision, environment, viewport, time budget, and trial number for a fair pair.
- Scored dimensions require evidence; acceptance tests cannot remain `not-run`; critical blockers override the aggregate score.
- Unit tests cover scorecard validation, pairing and aggregation behavior.

## What is not yet a benchmark result

A generated run folder or a passing unit test is not an executed model trial. A model's output is not a human review. No comparative performance claim may be made until both paired artifacts are implemented/tested under controlled conditions and independently scored with evidence.

## Required completion evidence

1. At least two paired trials per case, baseline and UDI-assisted, using the same model/version and controlled environment.
2. Saved prompts, model outputs, project commits, test logs, screenshots, context fingerprints and completed scorecards.
3. Blind or independently reviewed scoring where practical, with reviewer identity/role and disagreements recorded.
4. Aggregated median, range, paired deltas and limitations; no broad claims from a single task or model.

Current status: **framework validated; comparative human-reviewed benchmark not completed**.


## Retrieval benchmark is a separate result

A local 11-query retrieval pilot is recorded in `docs/validation/RETRIEVAL-QUALITY-BENCHMARK-2026-12-06.md`. Against the pre-change search implementation on the same private index, Hit@5 improved from 81.82% to 100%, MRR from 0.7576 to 1.0000 and mean nDCG@5 from 0.7563 to 0.9817. This supports a narrow claim about retrieval relevance on the pilot query set only.

It does **not** establish that UDI improves actual project outcomes. No controlled paired project implementation trials have been completed or human-scored. To make that claim, run at least three paired tasks on a real project snapshot with the same model/version, prompt, tools, time budget and acceptance tests; save both outputs and test evidence; and have an owner/reviewer score them blind where practical. Compare task acceptance, defects, rework, traceability and time-to-acceptance. Until then, the project-outcome status remains **not demonstrated**.
