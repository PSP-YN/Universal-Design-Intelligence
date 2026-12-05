# UDI UI/UX Evaluation Rubric

Use this rubric to review a real implementation, prototype or screenshot set. It is a structured heuristic, not a scientific measure of UX and not a replacement for user research.

## Scoring scale

| Score | Meaning | Evidence standard |
|---:|---|---|
| 0 | Broken / absent | Critical task or expected behavior fails; major barrier exists |
| 1 | Poor | Significant friction, inconsistency or accessibility barrier |
| 2 | Partial | Works in common cases but important gaps remain |
| 3 | Good | Clear, consistent and usable in the tested scope; minor issues remain |
| 4 | Strong | Deliberate, robust and validated across representative states and contexts |

Use **N/A** only with a written reason. Do not inflate scores because a screen looks attractive. If there is no real user evidence, label confidence low or medium and treat the score as provisional.

## Weighted dimensions

| Dimension | Weight | Review questions |
|---|---:|---|
| Task success and product clarity | 20% | Can the intended user understand the value and complete the primary task? Are outcomes and next actions clear? |
| Information architecture and comprehension | 15% | Is hierarchy scannable? Are navigation, labels, search and content structure understandable? |
| Interaction and feedback | 15% | Do controls behave as expected? Are affordances, feedback, constraints, undo and error recovery clear? |
| Accessibility and inclusion | 15% | Can people use it with keyboard, assistive technology, zoom, contrast and reduced motion? Are cognitive/language barriers considered? |
| Visual hierarchy and brand craft | 10% | Are typography, spacing, color, composition, imagery and density coherent and distinctive? |
| Responsive and input adaptation | 10% | Does it adapt to narrow/wide viewports, touch, pointer and keyboard without losing task capability? |
| Performance and resilience | 5% | Is it responsive under realistic network/device conditions? Are loading, offline and failure states designed? |
| Trust, privacy and safety | 5% | Are claims honest, data collection minimized, permissions clear and destructive actions safe? |
| System consistency and maintainability | 5% | Are tokens/components coherent, states reusable and implementation aligned with the project's architecture? |

Calculate each weighted contribution as `(score / 4) × weight`. Sum the contributions for a provisional score out of 100. N/A dimensions must be removed and remaining weights renormalized.

## Interpretation

- **90–100:** strong in the reviewed scope; still requires risk-based release checks.
- **80–89:** good; resolve significant issues before release.
- **70–79:** mixed; prioritize task, interaction and accessibility gaps.
- **Below 70:** redesign or repair core experience before expanding scope.

These bands are project heuristics, not universal benchmarks. A critical blocker overrides the numeric score.

## Critical blockers (override score)

- Primary task cannot be completed or data can be corrupted/lost.
- Keyboard users cannot reach or operate a critical workflow.
- Severe privacy/security flaw or deceptive consent/default.
- Critical content is misleading or fabricated.
- A destructive action has no appropriate protection or recovery.
- Major layout failure prevents use on the required target platform.

## Finding record

For each finding record:

- ID and exact screen/component/state.
- Dimension and severity (Blocker / Critical / Major / Minor / Polish).
- User impact and affected task/persona (persona must be evidence-based).
- Evidence: observed behavior, test result, source, screenshot or code reference.
- Confidence: High / Medium / Low.
- Root cause, recommended change and acceptance test.

## Evidence requirements by review type

- **Screenshot-only:** visual hierarchy and obvious content issues only; do not claim functional or accessibility validation.
- **Prototype:** validate interaction paths that are actually wired; note missing data and backend behavior.
- **Code + browser:** inspect DOM semantics, states, responsive behavior and actual runtime interactions.
- **User test:** observe representative participants completing realistic tasks; record success, errors, hesitation, time and qualitative feedback with consent.
- **Production:** include field performance, support/analytics evidence, security/privacy checks and regression monitoring where available.

## AI reviewer instructions

An AI may identify candidate issues and generate a provisional score, but it must cite the visible/code evidence for each finding, mark uncertainty, avoid claiming user validation, and state what it could not inspect. It must not infer that a UI is accessible from a screenshot or an axe pass alone.
