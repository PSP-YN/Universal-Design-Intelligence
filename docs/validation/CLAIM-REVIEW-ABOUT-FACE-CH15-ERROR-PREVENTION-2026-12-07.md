# Claim review — About Face, Chapter 15: Preventing Errors and Informing Decisions

**Date:** 2026-12-07  
**Review type:** assistant-assisted, selected-claim comparison  
**Source:** *About Face: The Essentials of Interaction Design*, 4th ed. (2014), supplied PDF, physical pp. 387–407 (printed pp. 357–377). Chapter opener and printed-page labels were checked in the extracted PDF text.  
**Decision vocabulary:** retain, qualify, or reject as a universal rule. This is not human editorial acceptance or a product conformance assessment.

## Claim decisions

### 1. Surface relevant object and process state in the working context
- **Source locator:** physical pp. 388–391 (printed pp. 358–361), rich modeless visual feedback (RVMF).
- **Source claim:** keep useful status and object attributes visible in the main workspace rather than forcing users to open dialogs to discover routine state.
- **Decision:** **Retain with qualification.** Persistent contextual state can reduce interruption and support recognition, but visual density, learnability, update frequency and user-configurable detail matter. The chapter itself notes that compact visual codes may not be immediately understandable to beginners; provide labels/help and a route to detail.
- **Current cross-check:** WCAG 2.2 SC 1.4.1 (Use of Color), 1.4.11 (Non-text Contrast), 4.1.2 (Name, Role, Value) and 4.1.3 (Status Messages). SC 4.1.3 covers qualifying status messages that do not receive focus; it is not a requirement to turn every persistent data display into a live announcement.
- **Acceptance tests:** status is visible in context and has a text/semantic equivalent; color is never the sole encoding; meaningful state changes are exposed programmatically; dynamic updates do not overwhelm assistive technology; users can inspect details without losing task context.

### 2. Treat audio as an optional feedback channel, never as the sole success/failure signal
- **Source locator:** physical pp. 391–393 (printed pp. 361–363), audible feedback and the proposal to use positive cues and silence for invalid input.
- **Source claim:** subtle positive sounds may reassure users; silence after an expected sound can signal a failed action and avoid punitive error beeps.
- **Decision:** **Reject the silence-as-error rule as a general interaction requirement; retain optional, restrained positive audio as a preference.** Silence is ambiguous (muted speakers, device routing, hearing differences, user context, audio failure) and is not an accessible or reliable negative signal. Never infer failure solely from absence of sound. Sound must supplement visible and programmatic feedback, not replace it.
- **Current cross-check:** WCAG 2.2 SC 1.4.2 (Audio Control) applies when audio on a web page plays automatically for more than three seconds; it does not require sound effects or positive audio feedback. SC 1.4.1 and 4.1.3 reinforce non-color-only and programmatically exposed feedback. For non-web ICT, EN 301 549 V4.1.1 includes corresponding requirements for use of colour and audio control.
- **Acceptance tests:** every success/failure state has visible and programmatic feedback independent of audio; sound can be disabled or adjusted; no continuous or repeated sound masks other content; sound is not the only cue; validate with audio muted and with assistive technology.

### 3. Undo should match the user's mental model and support safe exploration
- **Source locator:** physical pp. 394–396 (printed pp. 364–366), Undo rationale and design.
- **Source claim:** Undo is primarily a human recovery mechanism; it should map to users' expectations and enable safe experimentation rather than mirror internal implementation details.
- **Decision:** **Retain.** This is a durable interaction principle. However, “Undo” must describe a real, bounded recovery operation, not imply that external side effects have been reversed when they have not.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 (Error Prevention — Legal, Financial, Data) requires at least one of reversibility, checking/correction, or review/confirmation for specified legal, financial and user-data submissions/modifications/deletions. It does not require a universal Undo feature for every action.
- **Acceptance tests:** Undo label identifies the operation where ambiguity is possible; the resulting state is verified; undo/redo sequence is predictable; failure to reverse is reported honestly; operations with external side effects distinguish local rollback from compensating action.

### 4. Explanatory history and multi-step recovery should be designed around user goals, not only a raw function stack
- **Source locator:** physical pp. 397–403 (printed pp. 367–373), explanatory Undo, multiple/group/discontiguous/category-specific Undo and deleted-data buffers.
- **Source claim:** users need to understand what will be undone and may need recovery that goes beyond a blind last-in-first-out stack.
- **Decision:** **Retain the problem framing; qualify the proposed mechanisms.** Explanatory history, grouped operations and recovery buffers can help, but discontiguous Undo and category-specific stacks introduce complexity and can create hidden dependencies. Choose a model that is understandable, testable and consistent with the product's data semantics; do not add sophisticated history solely because it is technically possible.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 is relevant where its legal/financial/data scope applies; SC 4.1.2 applies to custom interactive history controls and their names, roles, values and state changes. WCAG does not prescribe a particular Undo-stack architecture.
- **Acceptance tests:** history entries use meaningful operation descriptions and timestamps/context where useful; users can preview the affected state or scope; grouped operations make their full impact clear; undoing a prior operation cannot silently corrupt dependent later work; keyboard and assistive-technology users can inspect and invoke recovery.

### 5. Recovery needs multiple time horizons: immediate Undo, deleted-item recovery and document versions
- **Source locator:** physical pp. 403–405 (printed pp. 373–375), deleted-data buffers, versioning/reversion and freezing.
- **Source claim:** a short Undo stack is insufficient for all recovery needs; users may need deleted-data recovery and longer-term version snapshots with comparison and reversion.
- **Decision:** **Retain with data-governance safeguards.** Distinguish immediate operation reversal, trash/deleted-item recovery, version history and immutable audit records. Define retention, access, privacy, storage and deletion policies. Version restore must not silently overwrite newer collaborative work; retain a recoverable pre-restore state.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 provides the applicable error-prevention alternatives for covered user-data operations. The criterion does not specify retention duration, versioning design or audit-log policy; these need product, legal and security requirements.
- **Acceptance tests:** users can identify the target document/item and version; compare before restore; see author/time/context where appropriate; restoration preserves a rollback point; concurrent edits and permissions are handled explicitly; retention and deletion behavior is documented and enforced.

### 6. When literal Undo is impossible, provide a truthful compensating or audited correction path
- **Source locator:** physical pp. 405–406 (printed pp. 375–376), “Undoing the undoable,” external actions and regulated records.
- **Source claim:** sending an email or recording certain financial/medical events may not be literally reversible; a delayed action window or an auditable compensating adjustment can better support the user's goal.
- **Decision:** **Retain.** Distinguish cancel-before-commit, rollback, recall (where genuinely supported), and compensating transaction. Never label a compensating entry as if it erased the original event. A short delay is a product choice, not a substitute for clear status, user authorization or domain controls.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 requires reversibility, checking/correction, or review/confirmation for its defined cases; it does not define financial/medical recordkeeping policy. Applicable sectoral law, audit standards and system-of-record rules must be checked separately.
- **Acceptance tests:** state whether an action is pending, committed, cancellable, recalled or compensated; show the actual result of a cancellation attempt; preserve immutable provenance where required; provide a correction workflow with an audit trail; never claim success until the authoritative system confirms it.

### 7. Preview, compare and what-if states reduce uncertainty before commitment
- **Source locator:** physical pp. 406–407 (printed pp. 376–377), Undo/Redo as comparison and preview thumbnails.
- **Source claim:** users benefit from comparing current and proposed states before applying consequential or visually significant changes.
- **Decision:** **Retain.** Preview should represent the likely committed result, identify assumptions and avoid destructive side effects. It is particularly useful for creative editing, configuration, publishing and batch changes.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 supports review/correction as one alternative for covered data operations; SC 1.4.1 and 4.1.2 apply to the presentation and semantics of interactive comparisons. Neither criterion mandates a preview control in every workflow.
- **Acceptance tests:** preview clearly distinguishes proposed from committed state; comparison is available without destroying the original; keyboard users can switch/inspect alternatives; non-text differences have textual equivalents where needed; commit is explicit and the final state is verified.

## Source and standards references

- W3C, [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/), especially SC 1.4.1, 1.4.2, 1.4.11, 3.3.4, 4.1.2 and 4.1.3.
- W3C WAI, [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/).
- W3C WAI, [Understanding SC 4.1.3: Status Messages](https://www.w3.org/WAI/WCAG21/Understanding/status-messages).
- ETSI, [EN 301 549 V4.1.1 (2026-09)](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf), including non-web software requirements mapped to WCAG 2.2 for use of colour and audio control.

## Scope, limitations and disposition

- Seven selected claim areas were compared with the supplied PDF text layer. This is not a line-by-line editorial review of the full chapter or complete visual audit of its figures.
- WCAG and EN 301 549 criteria are not a complete design specification for undo, version retention, regulated record correction or transaction semantics. Product-specific legal, security, privacy and platform requirements remain necessary.
- No product implementation or assistive-technology workflow was tested here. Acceptance tests above are proposed tests, not passed results.
- The source is a 2014 fourth edition. Historical platform examples are not treated as current product evidence.
- This is the sixth assistant-assisted CORE-07 pilot. The review manifest's human claim-review states remain `not_started`; reviewer, date and owner acceptance are not fabricated.
