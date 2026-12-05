# UDI Benchmark Suite

Compare AI-assisted design and implementation workflows on reproducible tasks. This is a human-evaluated internal benchmark, not a scientific model leaderboard.

## Files

- `cases.json`: versioned benchmark briefs and acceptance tests.
- `PROTOCOL.md`: fairness, paired baseline/UDI runs, execution and review protocol.
- `../scripts/udi_benchmark.py`: create, validate, score and compare runs.
- `runs/`: generated local run artifacts; keep screenshots, logs and scorecards here. Do not commit private project data or credentials.

## Quick start

```bash
python3 scripts/udi_benchmark.py new --case saas-dashboard --model "Model name/version" --baseline --trial 1
python3 scripts/udi_benchmark.py new --case saas-dashboard --model "Model name/version" --udi --trial 1

# Optional privacy/target overrides:
python3 scripts/udi_benchmark.py new --case saas-dashboard --model "Model name/version" --udi --no-profile --platform web --project "My benchmark workspace"
```

Use `--trial 2`, `--trial 3`, etc. for independent repetitions; each trial receives a distinct run directory. Use the generated `MODEL-PROMPT.md` as the exact prompt in both conditions; a regression test verifies baseline and UDI runs receive byte-identical task prompts. `BRIEF.md` contains the run-specific attachment instructions. UDI-assisted runs automatically generate `UDI-CONTEXT.md` from the local corpus and record its SHA-256 fingerprint plus the UDI Git revision; attach that file only for UDI-assisted trials. Baseline runs deliberately do not generate or include the context pack. Use `--no-profile` to exclude local owner preferences. Fill the corresponding `scorecard.json` with tool/model version, OS/browser/viewport/time budget, scores from 0–4, evidence for every scored dimension, N/A reasons where applicable, acceptance-test outcomes, environment and blockers.

```bash
python3 scripts/udi_benchmark.py score benchmarks/runs/<run-id>
python3 scripts/udi_benchmark.py compare benchmarks/runs/<baseline-run> benchmarks/runs/<udi-run>

# After creating and evaluating matching trial 1, 2, 3, ... runs:
python3 scripts/udi_benchmark.py aggregate \
  --baseline benchmarks/runs/<baseline-1> benchmarks/runs/<baseline-2> benchmarks/runs/<baseline-3> \
  --udi benchmarks/runs/<udi-1> benchmarks/runs/<udi-2> benchmarks/runs/<udi-3>
```

The scoring tool rejects missing evidence, invalid scores, unexplained N/A dimensions, missing UDI context fingerprints and acceptance tests left `not-run`. The full case-defined acceptance-test list must remain intact; every test needs a pass/fail/not-applicable result and evidence; N/A also needs a reason. Comparison requires exactly one baseline and one UDI-assisted run with the same case, model/version, tool, UDI revision, project commit and environment metadata, plus the same trial number. It recalculates both scores from the scorecards rather than trusting stored results, then reports the paired difference. A critical blocker overrides the score. The `aggregate` command requires matching trial numbers, the same case and model/version; it reports median scores, ranges and paired-delta median/range. Aggregate repeated paired trials separately and report sample size and conditions; do not generalize from one pair.
