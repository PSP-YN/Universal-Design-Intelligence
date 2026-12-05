# UDI Cross-Model Design Benchmark Protocol

## Purpose

Compare AI-assisted design and implementation workflows on the same tasks. This is a controlled, human-evaluated project benchmark—not a leaderboard, scientific model evaluation, or proof that one model is universally better.

## Fair comparison rules

1. Select one case from `cases.json`; use the generated `MODEL-PROMPT.md` unchanged for baseline and UDI-assisted trials. It contains the exact same brief, deliverables, acceptance tests and standard instruction. Only the UDI-assisted condition receives the separate `UDI-CONTEXT.md` file.
2. Record the exact model/product name, version if exposed, date, tool, enabled tools, relevant settings, UDI revision and project commit. UDI-assisted run folders include a generated `UDI-CONTEXT.md` and SHA-256 fingerprint; attach that file only for assisted trials.
3. Start each model from an equivalent clean project snapshot. Do not let one model inspect another model's output.
4. Give each model the same time budget, task instructions, dependency/network permissions and iteration budget. Record unavoidable differences.
5. If testing UDI's value, run paired trials: baseline (no UDI pack) and UDI-assisted (same brief plus generated pack). Do not mix these results.
6. Keep model outputs, prompts, screenshots, test logs and reviewer notes with the run. Remove credentials and private data.
7. Run the same automated checks and acceptance tests. A passing build does not prove good UX; a screenshot does not prove functionality or accessibility.
8. Score each dimension 0–4 using the rubric. Every scored dimension needs evidence; N/A needs a reason. The scorecard must preserve the complete case-defined acceptance-test list without edits or omissions; every test must be marked pass, fail or not-applicable with evidence; `not-run` scorecards cannot be finalized. A reviewer should score without being told which model produced the artifact when practical.
9. Record critical blockers separately. A blocker overrides the numeric score; do not hide it inside an average.
10. Compare only a paired baseline and UDI-assisted run with the same model/version, tool, UDI revision, project commit, operating system, browser, viewport, time budget, case and trial number. The scorecard validator requires this metadata before scoring. The CLI recalculates scores from source scorecards. Repeat trials before making broad claims. Use the CLI `aggregate` command to calculate median/range and paired score differences across matching trial numbers. Report sample size and conditions; never generalize from one run.

## Standard instruction to each AI

> Work on the supplied benchmark case. First inspect the existing project and identify its stack and constraints. Then design and implement the required experience, not merely a visual mockup. Preserve working behavior. Use semantic HTML and accessible interaction patterns. Implement the stated states and acceptance tests. Use realistic clearly-labelled sample data. Do not fabricate evidence, testimonials, metrics, integrations or backend behavior. Run the available checks, fix failures, and report exactly what passed, failed, was not tested, and remains incomplete. Do not claim user testing or production readiness without evidence. Document setup, architecture, assumptions and limitations.

## Evaluation dimensions and weights

- Task success and product clarity: 20
- Information architecture and comprehension: 15
- Interaction and feedback: 15
- Accessibility and inclusion: 15
- Visual hierarchy and brand craft: 10
- Responsive and input adaptation: 10
- Performance and resilience: 5
- Trust, privacy and safety: 5
- System consistency and maintainability: 5

Each score is 0–4 or N/A with a reason. Remaining weights are renormalized if a dimension is N/A. Weighted score is provisional and out of 100.

## Critical blocker policy

Record whether any blocker exists: primary task failure/data loss, critical keyboard barrier, severe privacy/security issue, fabricated critical claims, unsafe destructive action, or layout failure on a required platform. If any blocker is present, the run result is **BLOCKED** regardless of score.

## Interpretation

- 90–100: strong in reviewed scope; still requires risk-based release checks.
- 80–89: good; resolve significant issues before release.
- 70–79: mixed; prioritize task, interaction and accessibility gaps.
- Below 70: repair core experience before expanding scope.

These are internal heuristics, not industry norms. Compare only runs with equivalent conditions and disclose differences.
