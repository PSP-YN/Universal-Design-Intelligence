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
```

Use `--trial 2`, `--trial 3`, etc. for independent repetitions; each trial receives a distinct run directory. Run each generated `BRIEF.md` independently under equivalent conditions. Fill the corresponding `scorecard.json` with scores from 0–4, evidence for every scored dimension, N/A reasons where applicable, acceptance-test outcomes, environment and blockers.

```bash
python3 scripts/udi_benchmark.py score benchmarks/runs/<run-id>
python3 scripts/udi_benchmark.py compare benchmarks/runs/<baseline-run> benchmarks/runs/<udi-run>
```

The scoring tool rejects missing evidence, invalid scores and unexplained N/A dimensions. A critical blocker overrides the score. Compare only the same case and report the sample size and conditions.
