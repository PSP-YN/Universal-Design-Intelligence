# Product analytics, funnels and experiments

Use measurement to understand whether a product helps users complete meaningful tasks. Do not collect events simply because an analytics platform makes them easy to collect.

## Measurement contract

Every metric needs a decision it informs, a precise definition, an owner, a data source, a reporting cadence and known limitations. Separate product outcomes from diagnostic events and guardrail metrics.

### Event taxonomy

Use a stable event name and a small set of typed properties. Prefer verbs that describe user intent or a completed state, not implementation details.

| Event | Trigger | Useful properties | Do not include |
|---|---|---|---|
| `account_created` | Account creation confirmed | `method`, `plan_type` | Email, phone, name |
| `onboarding_step_completed` | A defined step completes | `step_id`, `flow_version` | Free-form user input |
| `primary_task_started` | User begins the core task | `task_type`, `entry_point` | Raw task content |
| `primary_task_completed` | Task reaches verified success | `task_type`, `duration_bucket`, `result_type` | Sensitive output payload |
| `primary_task_failed` | Task cannot complete | `task_type`, `failure_category` | Secrets, stack traces with user data |
| `help_opened` | User requests help | `topic`, `surface` | Search query text by default |

This is a starting taxonomy. Rename events to match the actual product and avoid logging identities, credentials, health data, private text or precise location unless a lawful, necessary and disclosed use case exists.

## Funnel template

1. **Eligible users** — users who could reasonably attempt the workflow.
2. **Entry** — users who start the primary task.
3. **Progress** — users who complete the critical intermediate step.
4. **Success** — users who complete the task with a verified outcome.
5. **Repeat value** — users who return and complete the task again within a defined window.

Report counts and conversion rates at each step. Define the denominator, cohort window, exclusions and attribution rule. Segment only when the sample size and privacy risk support it.

## Guardrails

- Task success and error rate
- Time to complete, including abandoned sessions
- Accessibility and performance regressions
- Support requests and user-reported confusion
- Consent, deletion and data-retention compliance

## Experiment design

State the hypothesis, target population, randomization unit, primary metric, guardrails, minimum detectable effect, sample-size method, duration, stopping rule and rollout/rollback plan before launch. Do not peek repeatedly and stop on a favorable fluctuation. Use a holdout or staged rollout where randomization is not appropriate.

Use `templates/experiments/experiment-brief.md` for a complete plan. An experiment is not valid merely because a dashboard displays a statistically significant number; check instrumentation, sample ratio, exposure, novelty, interference and practical effect size.

## Implementation and privacy

Instrument events at the product boundary after the state transition is confirmed. Keep an event schema versioned. Use consent-aware collection where required, minimize identifiers, set retention limits, restrict access and document deletion behavior. Analytics must not become a second copy of user content.
