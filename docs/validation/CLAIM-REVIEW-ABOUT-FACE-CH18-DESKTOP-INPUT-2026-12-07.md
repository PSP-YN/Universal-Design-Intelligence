# Claim Review — About Face, Chapter 18: Desktop Input and Direct Manipulation

**Review date:** 2026-12-07  
**Source:** supplied *About Face: The Essentials of Interaction Design* PDF, Chapter 18, selected passages at physical pp. 465–470 and the chapter's selection/drag-and-drop sections.  
**Review type:** assistant-assisted claim review against WCAG 2.2. This is not independent human editorial acceptance, a full chapter audit, or a product conformance evaluation.

## Claim decisions

| ID | Source claim | Assessment | Current interpretation |
|---|---|---|---|
| AF18-D1 | Desktop applications should support both mouse and keyboard for navigation and selection. | **Retain; strengthen to task-level coverage** | For web content, WCAG 2.2 SC 2.1.1 requires all functionality to be keyboard operable without timing-specific keystrokes, subject to its path-dependent exception. Test complete user tasks, not merely tabbing through visible controls. Also check SC 2.1.2 for keyboard traps. For native desktop software, use platform accessibility APIs and conventions; WCAG web criteria are a useful reference, not an automatic native-app certification. |
| AF18-D2 | Each mouse idiom should have a non-mouse alternative. | **Retain; distinguish input modalities** | Keyboard equivalence is important but does not cover all users who use touch, pen, trackball, head pointer or speech-controlled pointer emulation. Support concurrent input methods where practical and ensure the user can complete core workflows without requiring a particular device or precision movement. SC 2.5.7 specifically requires a single-pointer alternative for author-implemented dragging; keyboard support alone does not satisfy it. |
| AF18-D3 | Mouse-down followed by mouse-up on a control can provide a cancellation path by moving the pointer away before release. | **Retain; align with pointer cancellation** | For web content, SC 2.5.2 Pointer Cancellation requires at least one of: no down-event activation; completion on up-event with abort before completion or undo after; up-event reversal; or an essential down-event. Implement and test the appropriate pattern for each action. Do not rely on a visual pressed state alone as cancellation. |
| AF18-D4 | Avoid forcing repeated fine motor precision and large pointer travel; group related controls and reduce difficult movements. | **Retain as usability guidance; add measurable checks** | This is sound motor-usability guidance, but the book's examples are not WCAG thresholds. For web pointer targets, SC 2.5.8 sets a 24 × 24 CSS-pixel minimum subject to spacing and other exceptions; SC 2.5.5's 44 × 44 CSS-pixel target is Level AAA. Measure actual interactive targets and spacing, and test at real zoom and display scale. |
| AF18-D5 | Drag-and-drop should communicate source, target and insertion point, and support cancellation/forgiving thresholds. | **Retain; add non-drag pointer alternative** | For web content, SC 2.5.7 (AA) requires all functionality operated by dragging to be achievable with a single pointer without dragging, unless dragging is essential or user-agent controlled. Provide click/tap move controls, menus or equivalent controls. Keyboard operation is a separate requirement. Show valid targets and insertion feedback; allow cancellation and recovery. |
| AF18-D6 | Selection states and command consequences should be visible and predictable. | **Retain; make state programmatic and modality-independent** | Selection, focus, hover, pressed, disabled and drop-target states must not be communicated only by color or pointer hover. Expose appropriate names, roles, values and state changes to assistive technologies; ensure keyboard focus is distinct from selection. Provide clear confirmation/recovery for consequential changes. |

## Current standards cross-check

- **WCAG 2.2 SC 2.1.1 Keyboard (A):** all functionality must be keyboard operable, except where the underlying function depends on movement path rather than endpoints.
- **SC 2.1.2 No Keyboard Trap (A):** keyboard focus must be movable away from a component using a keyboard interface.
- **SC 2.5.2 Pointer Cancellation (A):** pointer actions must satisfy one of the specified down/up/abort/undo/reversal patterns, except where activation on down is essential.
- **SC 2.5.7 Dragging Movements (AA):** provide a single-pointer alternative that does not require dragging. This is separate from keyboard equivalence.
- **SC 2.5.8 Target Size (Minimum) (AA):** 24 × 24 CSS px minimum, subject to the criterion's spacing, equivalent, inline, user-agent and essential exceptions.
- **SC 2.5.5 Target Size (Enhanced) (AAA):** 44 × 44 CSS px, subject to its exceptions. Do not describe this as the AA minimum.
- **SC 1.4.1 Use of Color (A):** do not use color as the only visual means of conveying information, action, response or distinction.
- **SC 4.1.2 Name, Role, Value (A):** applicable UI components expose programmatically determinable names and roles, and states/properties/values that users can set are programmatically settable with changes available to user agents.

## Acceptance criteria for UDI-derived desktop interfaces

1. Complete every core workflow with keyboard only, including menus, toolbars, dialogs, selection, reordering and recovery; verify no keyboard trap.
2. For every pointer-triggered action, document its down/up behavior and test cancellation by moving away before release, aborting, or undoing as applicable.
3. Every drag operation has an equivalent click/tap path that does not require dragging; keyboard operation is separately tested.
4. Reordering and moving objects expose source, destination and insertion feedback, and a safe cancel/undo path.
5. Measure pointer targets in CSS pixels for web UI and check SC 2.5.8 exceptions; use 44 × 44 CSS px as a stronger AAA/usability target where feasible, not as the AA rule.
6. Selection, focus, hover, pressed, disabled and drop-target states are distinguishable without color alone and are exposed programmatically where applicable.
7. Test using at least one keyboard-only workflow and relevant assistive technologies; include touch, pen or alternative pointer input when the product supports them.

## Primary references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/).
- W3C WAI, [Understanding SC 2.5.7: Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements).
- W3C WAI, [Understanding SC 2.5.2: Pointer Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html).
- W3C WAI, [Understanding Guideline 2.5: Input Modalities](https://www.w3.org/WAI/WCAG22/Understanding/input-modalities.html).

## Limits and disposition

- Selected passages were compared against the extracted source text at physical pp. 465–470 and chapter sections covering selection and drag-and-drop. This is not a line-by-line review of all Chapter 18 claims.
- Source examples and platform-specific mouse conventions date from the 2014 fourth edition and should not be reused as current platform guidance without validation.
- WCAG 2.2 is a web-content standard. Apply platform-specific accessibility APIs and conventions for native desktop software; do not imply that this review certifies native software.
- WAI Understanding pages are informative explanations. WCAG 2.2 normative success criteria are the conformance basis.
- No human review state, reviewer, or owner acceptance was fabricated. The review manifest's claim-review state remains unchanged.
