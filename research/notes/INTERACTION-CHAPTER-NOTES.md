# Interaction Design — Deeper Source Notes

Review status: targeted retrieval of selected sections from the private corpus. PDF locators are extracted page indices, not guaranteed printed page numbers. The notes are concise paraphrases, not exhaustive chapter summaries.

## The Design of Everyday Things — Donald A. Norman

### Selected evidence
- PDF locator 23: visibility, appropriate clues and feedback are grouped as core design principles.
- PDF locator 67: continuous feedback about the results of actions is emphasized.
- PDF locator 96: affordances and constraints can work together to make the proper course of action apparent.
- PDF locator 119–120: slips and mistakes are distinguished; the distinction matters because they arise from different failure mechanisms.
- PDF locator 127: confirmation before command execution is discussed as one way computer systems attempt to prevent errors.
- PDF locator 145: errors that are difficult to discover or recover from are identified as a serious design problem.
- PDF locator 195: visibility, constraints, affordances, natural mappings and feedback are applied to computer systems.

### Derived practice
1. Make action possibilities discoverable through visible signifiers and meaningful constraints.
2. Provide feedback that confirms what changed, not merely that a click occurred.
3. Distinguish slips from mistakes when designing prevention and recovery; do not treat every user error as a confirmation-dialog problem.
4. Make important errors observable, understandable and recoverable.
5. Use confirmation selectively for consequential actions; prefer reversible actions and undo where practical.

### Validation
- Ask users to predict the effect of a control before using it.
- Observe whether they notice and understand state changes.
- Test whether a user can recover after an intentional slip and after a mistaken decision.
- Check whether confirmation dialogs provide enough context to make an informed choice.

## Don't Make Me Think, Revisited — Steve Krug

### Selected evidence
- PDF locator 38: scanning, satisficing and the reality of how people use the web are introduced.
- PDF locator 43: usability testing is used to reveal behavior that designers may not anticipate.
- PDF locator 135: the text advocates keeping usability testing simple enough to do frequently.
- PDF locator 139: do-it-yourself usability testing is described as a practical ongoing activity.
- PDF locators 189–190: mobile usability testing is considered, with differences in context and execution.
- PDF locators 233–237 are index material; printed page references include scanning, navigation and mobile testing. Do not cite index locators as if they were the body text.

### Derived practice
1. Assume users scan and make satisficing choices; make headings, labels and primary actions easy to recognize.
2. Use familiar conventions unless there is evidence that a novel pattern improves comprehension.
3. Test early and repeatedly with a small, task-focused process rather than postponing evaluation until a large formal study.
4. Test on the actual target device/context when touch, viewport, interruptions or mobility affect the task.
5. Prioritize the most confusing task failures instead of collecting cosmetic opinions.

### Validation
- Ask a first-time user to locate information and complete a realistic task without coaching.
- Record wrong turns, hesitation, backtracking and misunderstood labels.
- Repeat the same task after a change to see whether the observed problem was reduced.

## About Face — Alan Cooper, Robert Reimann, David Cronin and Christopher Noessel

### Selected evidence
- PDF locator 96: personas are grounded in research and used to represent user behavior and goals.
- PDF locators 133 and 136: goal-directed scenarios and distinct scenario types are described as part of the design process.
- PDF locator 145: the product should make the user's goals possible from the persona's perspective.
- PDF locator 240: status and progress cues are considered forms of visual feedback.
- PDF locator 286: progress feedback is described as an important element in maintaining a sense of flow.
- PDF locator 393: modeless feedback is discussed as a way to communicate without interrupting the user's task.
- PDF locator 660: modeless dialogs and undo are discussed in relation to keeping controls live and reversible.

### Derived practice
1. Frame interaction around researched user goals and scenarios, not around a list of internal features.
2. Use personas only when grounded in research; avoid fictional demographic detail presented as evidence.
3. Provide status/progress feedback that answers what is happening and what remains.
4. Prefer non-blocking feedback for routine outcomes; reserve modal interruption for decisions that truly require attention.
5. Support reversal and recovery where feasible; undo can be less disruptive than forcing a confirmation dialog before every action.

### Validation
- Test whether a user can state the goal and complete the key path without understanding internal system architecture.
- Observe whether status/progress feedback reduces uncertainty.
- Compare modal confirmation with undo/reversal for the same low-risk action.
- Verify that feedback is perceivable without blocking the next step.

## Cross-source synthesis

- Norman explains how users infer action and understand system response.
- Krug emphasizes scanning, convention and frequent practical usability testing.
- About Face connects interaction choices to researched goals, scenarios, feedback and reversible actions.
- The shared rule is to reduce uncertainty at the point of action while preserving user agency and recovery.

## Evidence boundaries

The source editions differ in age and locator semantics. These are selected passages, not exhaustive reviews. Verify current implementation against WCAG, platform guidance, browser standards and observed user behavior.
