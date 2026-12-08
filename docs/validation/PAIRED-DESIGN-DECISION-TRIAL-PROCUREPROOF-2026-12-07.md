# Paired design-decision trial — ProcureProof evidence passport (2026-12-07)

## Purpose

Test whether task-matched UDI research retrieval changes the quality and specificity of a real project design decision, beyond showing that its returned passages are more relevant. This is an exploratory, assistant-only paired review. It is not a blinded human study and does not establish causal user-outcome improvement.

## Frozen conditions

| Control | Condition A — baseline | Condition B — UDI-assisted |
|---|---|---|
| Project snapshot | Same read-only ProcureProof working tree | Same read-only ProcureProof working tree |
| Task | Same supplier evidence passport audit prompt from `benchmarks/applied_project_cases.json` | Same prompt |
| Source corpus | Same local SQLite corpus | Same local SQLite corpus |
| Retrieval implementation | Exact committed `scripts/udi_design.py` at Git revision `4a76318` (`git show HEAD:scripts/udi_design.py`, loaded from a temporary file and removed after the run) | Current uncommitted strict retriever in `scripts/udi_design.py` |
| Retrieval limit | 12 passages | 12 passages maximum |
| Project inspection | Same source files and migration | Same source files and migration |
| Review mode | Static code/schema inspection; no edits | Static code/schema inspection; no edits |

The baseline is now a true source-revision baseline, unlike the reconstructed broad baseline in the earlier three-project pilot. The source revision was loaded without checking out, resetting or modifying the repository. The private corpus and project files were unchanged.

## Fixed task and acceptance criteria

Audit the supplier evidence passport workflow for an Indian MSME procurement user. The workflow must make document type, issuer, reference, expiry and review status understandable; distinguish team review from independent issuer verification; prevent false trust; and avoid unsupported authenticity claims.

A useful decision must:

1. Identify a concrete user-facing ambiguity grounded in current code.
2. Distinguish team review, external issuer verification and document authenticity.
3. Avoid inventing certificate-specific legal or expiry rules.
4. Recommend a minimal, implementable change with an observable acceptance test.
5. State what cannot be concluded from the book corpus or static inspection.

## Retrieval results

### Condition A — committed baseline (`4a76318`)

The baseline selected six broad topics: interaction, accessibility, visual, research, content and frontend. It returned 12 passages. None matched the two manually reviewed gold source/locator pairs for this task (0/12). The returned passages included generic affordance, accessibility, typography, composition, interview, hypothesis, content-design and responsive-design material. One UX-writing passage was topically adjacent but did not reach the gold-set label/status passage.

### Condition B — strict UDI retrieval

The strict retriever selected interaction, accessibility and content, then returned two passages:

- *About Face*, locator 388 — persistent modeless feedback can communicate object/process status and attributes without interrupting the task.
- *Strategic Writing for UX*, locator 81 — labels and descriptions reduce interpretation effort in information-dense interfaces.

Both were manually judged relevant to the task (2/2). These sources support status presentation and label clarity; they do not establish issuer authenticity, GST/PAN/Udyam rules, certificate expiry policy or legal compliance.

| Measure | Baseline | UDI strict |
|---|---:|---:|
| Passages returned | 12 | 2 |
| Gold-relevant passages | 0 | 2 |
| Precision over returned passages | 0.00 | 1.00 |
| Recall over the two selected gold pairs | 0.00 | 1.00 |
| Non-gold passages returned | 12 | 0 |

The gold set contains only two manually selected passages. These figures measure agreement with that small set, not full-library recall or general retrieval quality.

## Project inspection and paired decision

Read-only files inspected:

- `ProcureProof/src/app/page.tsx`, especially `saveEvidence` (line 52), `reviewEvidence` (line 53), the Evidence passport table (line 69), and the evidence-entry modal (line 75).
- `ProcureProof/supabase/migrations/20261121152159_procureproof_schema_snapshot.sql`, especially `review_state` enum (line 5) and `supplier_evidence` columns (lines 163–180).

### Shared code facts (both conditions)

- New evidence is inserted with `status: 'needs_review'`.
- The entry form captures evidence type, issuer, reference number and `valid_until`.
- The review action is labelled **Reviewed**, but writes the database status **`accepted`** and records reviewer identity/time.
- The success notice explicitly says the evidence was reviewed by the team and is not independently verified.
- The table displays the raw status string (`accepted`) with the positive/good visual treatment. The table's final note clarifies that team review does not prove authenticity or active GSTIN and instructs users to verify with the issuer.
- The `review_state` enum includes `expired`, but the inspected page code does not derive an expired state from `valid_until` or show an expiry warning. A full repository-wide runtime/data-path audit was not part of this trial.
- The supplier aggregate is set to `manual_review` after both acceptance and rejection; it does not claim the supplier is verified.

### Decision produced under Condition A

The baseline retrieval pack provides little direct design evidence for the status/label problem. A code-only review can still find the semantic mismatch between the **Reviewed** action, the persisted **accepted** state and the positive table treatment, but it has no directly retrieved evidence passage to support a precise status-feedback/label recommendation. The broad pack consumes more context without surfacing the most relevant status and label guidance.

### Decision produced under Condition B

The UDI passages support a narrower recommendation: preserve the underlying team-review event, but do not expose the ambiguous database enum `accepted` as the user-facing status. Present a plain-language status such as **Team reviewed** and a separate, persistent **Issuer verification: Not checked** state. Keep rejection distinct. Add a derived expiry warning only after defining and testing date semantics (timezone, date-only comparison and missing/unknown expiry); do not imply a document is valid merely because its date has not passed.

### Selected design decision

**Adopt the explicit two-dimension status model as the next product-design recommendation; do not change the project code in this trial.**

- Dimension 1 — team review: `Needs review`, `Team reviewed`, or `Rejected`.
- Dimension 2 — external verification: `Not checked`, `Issuer checked` (only with a recorded source, check date and outcome), or `Unable to verify`.
- Expiry: show `Expiry not provided`, `Expires on [date]`, or `Expired` only when a documented date rule has been applied. Expiry is not a proxy for authenticity.

The UI should not label an evidence item `Verified` unless the product records what authority/source was checked, when, by whom or by what authorized process, and what result was returned. A human review of an uploaded file is not issuer verification.

### Acceptance checks for a future implementation

1. Clicking **Reviewed** results in a visible **Team reviewed** status, not a user-facing `accepted` label.
2. The UI simultaneously communicates **Issuer verification: Not checked** until an issuer check is actually recorded.
3. A rejected item cannot be styled or announced as successfully reviewed/verified.
4. Missing expiry is shown as unknown/not provided, not as current.
5. Expired status is derived from a documented date-only rule and covered by boundary tests.
6. Keyboard and screen-reader users receive the same status meaning as sighted users; color is not the sole status cue.
7. No claim of legal validity, active registration or authenticity is made without a separately sourced check.

## Paired scorecard

| Criterion | Baseline | UDI-assisted | Basis |
|---|---|---|---|
| Retrieval relevance | 0/2 gold pairs | 2/2 gold pairs | Exact committed baseline vs strict retrieval on same corpus |
| Identifies status/label ambiguity | Yes, from code inspection | Yes, from code inspection | Shared project snapshot; not uniquely attributable to UDI |
| Evidence-backed status/label recommendation | Weak: no gold passage retrieved | Stronger: two directly relevant passages | Retrieved evidence supports feedback and labels |
| Separates team review from issuer verification | Yes, after reading code | Yes, after reading code and retrieved evidence | Project code already contains the distinction in notices/footnotes |
| Expiry behavior recommendation | No sourced expiry rule; project code shows no derivation in inspected page | Same; explicitly recommends date-semantics tests before implementation | Neither retrieved book passage supports certificate expiry rules |
| Implementation feasibility | High | High | Recommendation is limited to status presentation and recorded verification state |
| Actual implementation / user outcome | Not measured | Not measured | No code change, runtime test, user test or time-on-task measurement |

## Interpretation

The trial supports a narrow conclusion: replacing the broad legacy retrieval pack with strict task-matched UDI evidence improves the evidence available for a specific status/label design decision (0/2 versus 2/2 selected gold passages) and makes the rationale more directly supportable. It does **not** prove that UDI independently discovered the project issue, caused a better final decision, reduced review time, improved implementation quality or improved supplier comprehension. The underlying issue is visible in the project code under either condition; the UDI contribution is the relevance and specificity of the supporting design evidence.

This is not blind-scored: the same assistant inspected both conditions and wrote the comparison. A human reviewer should confirm the proposed wording and the intended semantics before implementation. No project code, database, production data or deployment was modified.

## Reproduction

From the UDI repository, the baseline module was extracted transiently with `git show 4a76318:scripts/udi_design.py` to `scripts/.udi_design_baseline_trial.py`, imported against the same local corpus, and deleted immediately after the run. The strict condition imported the current working-tree `scripts/udi_design.py`. The comparison output recorded baseline topics/passages and strict topics/passages. No Git checkout/reset, commit, push or project edit occurred.
