# Claim review — About Face, Chapter 21: Controls and Dialogs

**Date:** 2026-12-07  
**Review type:** assistant-assisted, selected-claim comparison  
**Source:** *About Face: The Essentials of Interaction Design*, 4th ed. (2014), supplied PDF, physical pp. 619–684 (printed pp. 589–654). The PDF physical-page mapping is cross-checked against the printed page labels visible in the extracted text.  
**Decision vocabulary:** retain, qualify, or reject as a universal rule. This is not human editorial acceptance or a product conformance assessment.

## Claim decisions

### 1. Choose a control by the user's task and the semantic choice set
- **Source locator:** physical pp. 619–620 (printed pp. 589–590), control taxonomy; physical pp. 623–640 (printed pp. 593–610), selection-control discussion and hierarchy guidance.
- **Source claim:** controls serve imperative, selection, entry, and display purposes; selection idioms should match the nature of the available choices, and tree controls should represent genuine hierarchies.
- **Decision:** **Retain, with implementation-specific qualification.** The taxonomy is a useful design heuristic, not a formal accessibility taxonomy. Native controls should be preferred when they expose the required semantics and behavior; a custom widget incurs responsibility for its complete interaction model.
- **Current cross-check:** WCAG 2.2 SC 2.1.1 (Keyboard), 2.1.2 (No Keyboard Trap), 2.4.3 (Focus Order), and 4.1.2 (Name, Role, Value). WAI-ARIA Authoring Practices describe expected keyboard patterns for particular composite widgets; APG is implementation guidance, not itself a WCAG conformance standard.
- **Acceptance tests:** every option has a programmatic name and state; selection changes are perceivable; the widget follows its documented keyboard model; focus order remains meaningful; keyboard users can enter and leave the widget without a trap. Test with keyboard and at least one supported screen reader/browser combination.

### 2. A button, link, and icon-only action must not be interchangeable visual decoration
- **Source locator:** physical pp. 620–623 (printed pp. 590–593), buttons, icon buttons, and hyperlinks.
- **Source claim:** buttons initiate actions; links navigate; replacing action controls with links can confuse users about the result.
- **Decision:** **Retain.** The distinction remains a strong semantic and expectation-setting rule. An icon-only action needs an accessible name; visible text and programmatic name should remain consistent.
- **Current cross-check:** WCAG 2.2 SC 2.1.1 and 4.1.2; SC 2.5.3 (Label in Name) applies where a visible label exists.
- **Acceptance tests:** activation produces the action/navigation promised by the control; keyboard activation works; accessible name communicates purpose; visible label is included in the accessible name where applicable; no action is exposed only through a pointer event.

### 3. Bounded entry and validation should prevent avoidable errors without silently changing user intent
- **Source locator:** physical pp. 640–647 (printed pp. 610–617), bounded/unbounded entry and validated entry; physical pp. 672–678 (printed pp. 642–648), error prevention and useful error recovery.
- **Source claim:** use bounded controls when the valid domain is finite; validation should not become an avoidable obstacle; when an error must be reported, explain it and offer a useful recovery path.
- **Decision:** **Retain with qualification.** Constrain input only when the domain boundary is real and understandable. Do not silently coerce, truncate, or substitute consequential values. Validate on the server as well as the client when data integrity or security depends on it. Error prevention does not justify hiding a user's actual input or removing a meaningful choice.
- **Current cross-check:** WCAG 2.2 SC 3.3.1 (Error Identification), 3.3.2 (Labels or Instructions), 3.3.3 (Error Suggestion), and 3.3.4 (Error Prevention — Legal, Financial, Data). SC 3.3.4 applies to the specified legal, financial, data-modification/deletion and test-response cases; it is not a blanket requirement to confirm every form.
- **Acceptance tests:** detected errors identify the affected field in text; correction suggestions are provided when known and safe; labels/instructions are programmatic; invalid input is not silently rewritten; consequential submissions provide reversibility, checking with correction, or review/confirmation as applicable.

### 4. Dialogs should support a focused secondary task, not become the application's primary navigation architecture
- **Source locator:** physical pp. 655–660 (printed pp. 625–630), appropriate dialog use and modal/modeless behavior; physical pp. 667–671 (printed pp. 637–641), tabbed, expanding and cascading dialogs.
- **Source claim:** primary interactions belong in the primary workspace; dialogs are appropriate for focused, infrequent, dangerous or separate tasks; nested/cascading dialogs can obscure scope and increase confusion.
- **Decision:** **Retain, with modality qualification.** The main-workspace principle is sound, but modal dialogs are not inherently bad. Use modality only when the task truly requires interruption and isolation; do not create modal mazes or hide essential workflow state.
- **Current cross-check:** WAI-ARIA APG Modal Dialog Pattern: move focus into the dialog, contain its tab sequence while modal, support Escape where appropriate, and return focus to the invoking control or a logical workflow successor. WCAG 2.2 SC 2.1.1, 2.1.2, 2.4.3 and 4.1.2 remain the normative web-content checks; APG supplies a concrete pattern, not an independent conformance claim.
- **Acceptance tests:** dialog has a programmatic name; opening places focus at a context-appropriate location; Tab/Shift+Tab stay within a true modal; keyboard dismissal is available where safe; background content is actually inert if modal is declared; closing restores focus logically; the dialog is usable at zoom and narrow viewport sizes.

### 5. Progress and routine status should be communicated in context and remain perceivable
- **Source locator:** physical pp. 662–665 (printed pp. 632–635), process and notification dialogs; physical pp. 679–680 (printed pp. 649–650), replacing unnecessary alerts with in-context status.
- **Source claim:** show process state, avoid unnecessary interruption, and keep important notifications available for later review.
- **Decision:** **Retain, but reject the source's implication that every status must be visual-only or modeless.** Feedback must match urgency and task; users need to perceive progress, completion, failure, and cancellation through their chosen presentation and assistive technology.
- **Current cross-check:** WCAG 2.2 SC 4.1.3 (Status Messages) requires qualifying status messages that do not receive focus to be programmatically determinable so assistive technologies can present them without moving focus. W3C's Understanding document explicitly distinguishes a dialog that takes focus from a status message; do not add redundant live announcements to every focused dialog.
- **Acceptance tests:** background progress/completion messages have an appropriate programmatic role; status updates do not steal focus; messages contain enough context; important notifications can be revisited; frequent updates do not create excessive screen-reader chatter; errors requiring immediate action receive an appropriate focused interaction.

### 6. Error messages should identify the problem and provide a concrete recovery path
- **Source locator:** physical pp. 672–678 (printed pp. 642–648), error-dialog critique, error prevention, and actionable recovery.
- **Source claim:** avoid blame, explain what happened, and offer a way to resolve the problem rather than a bare acknowledgement.
- **Decision:** **Retain.** The chapter's broad preference to eliminate almost all errors is too absolute: systems must still report failures users need to understand. The durable principle is to prevent avoidable failures and make unavoidable errors specific, respectful and recoverable.
- **Current cross-check:** WCAG 2.2 SC 3.3.1 and 3.3.3; SC 4.1.3 only when the error is surfaced as a status message without focus. A focused error dialog is a change of context and is not automatically a SC 4.1.3 status message.
- **Acceptance tests:** error text names the affected item and describes the issue; known safe correction is offered; recovery action is explicit; user-entered data is preserved where feasible; a failed operation is not falsely reported as successful; assistive technology receives the same essential information.

### 7. Confirmation dialogs should be risk-based; reversibility is not a universal substitute for consent
- **Source locator:** physical pp. 681–683 (printed pp. 651–653), confirmation habituation, undo, reversibility and modeless warning.
- **Source claim:** routine confirmations train users to dismiss them; undo and persistent feedback can replace many low-value confirmation prompts.
- **Decision:** **Qualify materially.** Reduce repetitive low-risk prompts when a tested, discoverable recovery path exists. Do not adopt “do, don't ask” or “make all actions reversible” as universal rules. Explicit approval/review may still be necessary for irreversible deletion, external publication, privacy/permission changes, financial commitments, legal actions or safety-critical operations. A confirmation is not a substitute for clear consequences or authorization.
- **Current cross-check:** WCAG 2.2 SC 3.3.4 requires at least one of reversibility, checking/correction, or review/confirmation for its defined legal/financial/data cases. It does not prescribe one universal confirmation pattern. WAI-ARIA APG alert-dialog guidance can inform focused urgent decisions, but semantics do not decide whether the product should ask.
- **Acceptance tests:** classify action impact and reversibility; low-risk reversible actions have discoverable undo; high-impact actions disclose target and consequence before execution and require the appropriate authorization; review/correction is available where SC 3.3.4 applies; confirmation wording names the action rather than asking a vague “Are you sure?”; no routine prompt is trained into automatic dismissal.

## Source and standard references

- W3C, [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/), especially SC 2.1.1, 2.1.2, 2.4.3, 2.5.3, 3.3.1–3.3.4, 4.1.2 and 4.1.3.
- W3C WAI, [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/).
- W3C WAI, [Understanding SC 4.1.3: Status Messages](https://www.w3.org/WAI/WCAG21/Understanding/status-messages).
- W3C WAI-ARIA Authoring Practices Guide, [Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).

## Scope, limitations and disposition

- Seven selected claim areas were compared with the supplied PDF text layer. This is not a line-by-line independent editorial review of every control example or illustration in the chapter.
- WCAG is a web-content standard. Native desktop/mobile products need platform accessibility API and assistive-technology testing; do not claim WCAG conformance for native software solely from this cross-check.
- APG is a design/implementation pattern resource, not a normative WCAG success criterion. Test the actual browser/AT combinations supported by the product.
- The source is a 2014 fourth edition. Its platform examples are historical; the review preserves useful interaction principles while replacing blanket recommendations with current, risk-aware criteria.
- No product implementation was tested here. Acceptance tests above are proposed tests, not passed results.
- This is the fifth assistant-assisted CORE-07 pilot. The review manifest's human claim-review states remain `not_started`; reviewer, date and owner acceptance are not fabricated.
