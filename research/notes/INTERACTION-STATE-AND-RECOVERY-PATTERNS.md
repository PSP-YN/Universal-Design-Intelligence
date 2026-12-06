# Interface Pattern Reference: Interaction States, Feedback and Recovery

> **Entry type:** cross-source pattern synthesis  
> **Status:** reviewed working reference; validate technical implementation against current platform standards  
> **Domains:** interaction design, usability, accessibility, frontend behavior  
> **Applies to:** web and app interfaces with user-triggered actions, asynchronous work, forms or changing data  
> **Confidence:** source-derived principles plus practitioner synthesis  
> **Source note:** PDF locator numbers in linked notes are extraction indices, not guaranteed printed page numbers.

## Purpose

An interface is not a collection of static screens. It is a system that changes in response to user input, network conditions, permissions, validation, background work and failures. Designing only the default state leaves users to discover what happened, whether an action worked and how to recover.

Use this reference when specifying a component, flow or screen. It provides a state model and decision rules; it is not a mandate to show every state simultaneously.

## 1. The state model

For each interactive element or task, identify the states that are meaningful to the user.

| State | User question | Required design response |
|---|---|---|
| Resting/default | What is this and what can I do? | Clear purpose, affordance, label and available action |
| Hover | Is this interactive? | Pointer feedback where hover exists; never make hover the only disclosure |
| Focus | Where am I in keyboard navigation? | Visible, unobscured focus indicator and logical focus order |
| Pressed/active | Did the interface register my input? | Immediate, perceivable activation feedback |
| Selected | What choice is currently active? | Persistent selected state, not color alone |
| Disabled/unavailable | Why can't I do this? | Clear disabled semantics and, when not obvious, explanation of the prerequisite |
| Loading/pending | Is work happening? | Progress or pending feedback; prevent unsafe duplicate actions |
| Success/complete | Did it work and what changed? | Confirmation tied to the actual persisted outcome and a useful next step |
| Empty/no results | Is there data, or did my query fail? | Explain the condition and offer an appropriate next action |
| Error | What failed? | Plain-language issue, preserved input where possible and a recovery path |
| Partial/offline | What is available and what is not synced? | Explicit limits, local/remote status and safe retry behavior |

Not every control needs all states. A static link does not need a loading state unless navigation itself is deferred. A form submission, upload or payment-like action usually needs pending, success and failure behavior.

## 2. Feedback must reflect system truth

A user action should produce timely feedback that accurately describes the system state.

**Use this sequence for consequential actions:**
1. Acknowledge input immediately.
2. Show pending state if completion is not immediate.
3. Prevent duplicate activation when repeating the action could cause duplicate effects.
4. Report success only after the system confirms completion.
5. If it fails, preserve user input and explain how to recover.
6. If the result is uncertain (for example, a network timeout after a request), do not claim either success or failure without reconciliation.

Do not use a success toast before persistence. Do not animate a control as complete when the underlying operation can still fail. Do not make an indefinite spinner the only explanation for long-running work.

**Evidence basis:** the interaction synthesis records feedback and represented/system model principles from *About Face* (PDF locators 392–393) and *The Design of Everyday Things* (OCR locator 41). See [Interaction and usability notes](INTERACTION-AND-USABILITY.md) and [operational principles P07–P09a](OPERATIONAL-DESIGN-PRINCIPLES.md).

## 3. Forms: validation and recovery

### Before submission
- Label each control by purpose; placeholder text is not a replacement for a persistent label.
- State format requirements before the user makes an error.
- Group related fields and use appropriate input types and autocomplete semantics.
- Do not reject valid input merely because it differs from an overly narrow expected format.
- Distinguish required from optional fields.

### During validation
- Validate constraints on the server or trusted boundary as well as in the client.
- Use inline feedback for a specific field and a form-level summary when several fields fail.
- Associate error text programmatically with the relevant control.
- Move focus to a useful error summary or first invalid field after failed submission when that improves recovery; do not unexpectedly steal focus during ordinary typing.
- Explain how to fix the issue, not merely that the value is invalid.
- Preserve valid user input after errors.

### After submission
- Disable or otherwise guard duplicate submission while pending when duplicates would be harmful.
- Keep the submit status perceivable to assistive technology.
- On success, state what happened and what the user can do next.
- On server failure, preserve the form and provide a retry or alternative path.

**Avoid:** red border as the only error signal; clearing the entire form after one error; validation that appears only after the user has left the page; silently changing user-entered values; treating client validation as a security boundary.

**Evidence basis:** *A Web for Everyone* selected notes on semantic structure, labels and keyboard focus; *HTML & CSS QuickStart Guide* form semantics; current requirements must be cross-checked against [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and current HTML/browser documentation. See [accessibility and frontend notes](ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md).

## 4. Loading, empty and error states are different

Do not collapse these states into one generic message.

- **Loading:** the request is in progress. Keep the user's context stable and indicate progress where duration warrants it.
- **Empty:** the request succeeded but there is no content yet. Explain whether the user should create, import, invite or wait.
- **No results:** data exists but the current filter/search matches nothing. Offer a clear way to broaden or clear the query.
- **Error:** the request did not complete. Explain retryability and preserve the user's query or work.
- **Offline:** the client cannot currently reach the service. State whether changes are saved locally, queued or unavailable. Never imply sync has occurred before confirmation.

For a first-use empty state, explain the purpose of the area and one primary next step. For a filtered no-results state, do not suggest creating the first record if records already exist outside the filter.

## 5. Destructive and irreversible actions

Use stronger safeguards in proportion to impact, not indiscriminate confirmation dialogs.

- Prefer undo or reversible operations when feasible.
- Name the object and consequence clearly.
- Put the least destructive action first where practical.
- Require explicit confirmation for high-impact irreversible operations.
- Do not use ambiguous labels such as "Continue" for a destructive final action.
- Explain dependencies or affected items before deletion.
- Make cancellation and escape routes predictable.
- Verify authorization and current object state on the server; a confirmation dialog is not a security control.

A confirmation step is not automatically safer: repeated low-value prompts train users to approve without reading. Use confirmation only when it meaningfully reduces risk.

## 6. Keyboard, focus and assistive technology

- All essential actions must be reachable and operable without a pointer.
- Focus must be visible, logical and not trapped except within correctly implemented modal interaction.
- After navigation or modal close, restore focus to a sensible location.
- Dynamic status messages must be exposed appropriately without flooding screen readers.
- Do not communicate state through color alone.
- Native HTML semantics are preferred; ARIA supplements semantics where native elements are insufficient.
- Test actual interaction with keyboard and assistive technology; automated checks alone cannot establish usability.

Refer to [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for normative criteria. Do not describe this checklist as WCAG certification.

## 7. Responsive and localization considerations

- Ensure focus indicators, validation text, status messages and action labels remain visible at narrow widths and high zoom.
- Allow labels and errors to wrap; avoid fixed heights that clip translated text.
- Do not rely on hover for essential information on touch devices.
- Consider keyboard, touch, switch and voice input where relevant to the audience.
- Test long localized strings, Indic scripts, text expansion and mixed-direction content where applicable.
- Preserve the relationship between a field and its error when the layout reflows.

## 8. Validation matrix

For each critical flow, test at least:

| Scenario | Expected result |
|---|---|
| Keyboard-only completion | Every action is reachable; focus remains visible and logical |
| Slow network | Pending state appears; duplicate effects are prevented |
| Server rejects input | Errors are actionable; user input is preserved |
| Network fails before request reaches server | Clear failure and safe retry |
| Timeout after request may have succeeded | State is reconciled before retry or success claim |
| Empty first-use account | Helpful explanation and one clear next step |
| Search/filter has no match | Query can be edited or cleared |
| Narrow viewport / zoom | No clipped controls, labels or error text |
| Screen reader | Names, roles, values and status changes are understandable |
| Repeated activation | No duplicate high-impact operation |
| Permission denied | No protected data is exposed; recovery path is clear |
| User cancels | No unintended mutation; focus returns sensibly |

## 9. Design review questions

1. What does the user believe happened after each action?
2. Does the feedback reflect the actual system state?
3. Can the user recover without losing work?
4. Are pending, empty, no-result, offline and error states distinct?
5. Does the design prevent predictable mistakes without hiding valid choices?
6. Can keyboard and assistive-technology users complete the same task?
7. Does the pattern still work with long text, localization and narrow layouts?
8. Are irreversible actions proportionately safeguarded?
9. Which claims are standards requirements, and which are design heuristics?
10. What observable test could falsify the design assumption?

## Related library entries

- [Interaction and usability synthesis](INTERACTION-AND-USABILITY.md)
- [Operational design principles](OPERATIONAL-DESIGN-PRINCIPLES.md)
- [Accessibility and frontend engineering](ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md)
- [Current frontend standards cross-check](CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md)
- [UDI editorial quality standard](../../library/EDITORIAL-QUALITY-STANDARD.md)
