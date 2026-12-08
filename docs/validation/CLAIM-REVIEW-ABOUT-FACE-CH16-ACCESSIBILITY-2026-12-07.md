# Claim Review — About Face, Chapter 16: Accessibility

**Review date:** 2026-12-07  
**Source:** supplied *About Face: The Essentials of Interaction Design* PDF, Chapter 16, physical pp. 409–434; accessibility section at physical pp. 427–431 (printed pp. 399–403).  
**Review type:** assistant-assisted comparison of selected source claims against WCAG 2.2 and W3C WCAG2ICT guidance. This is not independent human editorial acceptance or a product conformance audit.

## Claim decisions

| ID | Source claim | Assessment | Required current interpretation |
|---|---|---|---|
| AF16-A1 | Applications should leverage operating-system accessibility tools and standard APIs. | **Retain; make platform-specific** | Use the platform's accessibility APIs and semantic control primitives so assistive technologies can inspect names, roles, values/states and relationships. Test with actual platform screen readers and input services. WCAG2ICT provides guidance for applying WCAG 2.2 to non-web software; it does not make every web technique directly transferable to every native platform. |
| AF16-A2 | Applications should not override user-selected accessibility settings. | **Retain; broaden** | Respect OS text scaling, contrast/color preferences, reduced-motion preferences, input settings and assistive-technology operation where the platform exposes them. Avoid hard-coded visual assumptions and provide app-level alternatives where system support is insufficient. Verify behavior on each supported OS; do not claim WCAG conformance solely because system settings are respected. |
| AF16-A3 | Desktop applications should support keyboard traversal, accelerators and rational focus order. | **Retain; formalize tests** | For web content, WCAG 2.2 SC 2.1.1 requires all functionality to be keyboard-operable (subject to its path-dependent exception), and SC 2.1.2 prohibits keyboard traps. Test all tasks, focus order, escape/recovery, dialogs, menus and custom widgets. For native software, apply relevant platform conventions and WCAG2ICT guidance rather than assuming web DOM techniques apply unchanged. |
| AF16-A4 | Provide display options, redundant visual/audible output and text equivalents; do not rely on color alone. | **Retain; correct obsolete numeric guidance** | Do not carry forward the book's “80 percent” contrast prescription as a measurable accessibility threshold. For web content, test applicable WCAG 2.2 contrast criteria (including SC 1.4.3 and 1.4.11), use of color (1.4.1), non-text alternatives (1.1.1), and programmatic name/role/value (4.1.2). Important information and status must not be audio-only or visual-only where that would exclude users; choose equivalent modalities based on the task. |
| AF16-A5 | Avoid flashing, flickering, blinking and uncontrolled motion. | **Retain; replace obsolete threshold** | The book's “greater than twice a second” rule is not the current WCAG test. WCAG 2.2 SC 2.3.1 addresses more than three flashes in any one-second period unless below the general and red flash thresholds. SC 2.2.2 covers qualifying moving, blinking, scrolling or auto-updating content that starts automatically, lasts more than five seconds and is presented alongside other content. SC 2.3.3 (AAA) addresses disabling non-essential interaction-triggered animation. Respect reduced-motion preferences as a strong platform/product practice; do not mislabel that preference alone as blanket WCAG AA conformance. |
| AF16-A6 | Use simple language, consistent layouts and adequate or adjustable response time. | **Retain; separate criteria** | Clear language and consistent task flows are usability guidance, not single WCAG success criteria. For web time limits, SC 2.2.1 requires users to turn off, adjust, or extend most author-set limits, subject to stated exceptions; SC 2.2.2 may apply to moving/auto-updating content. The source's “10 times average response time” is not the WCAG 2.2.1 formula: WCAG specifies adjustment to at least ten times the default time limit or its alternative warning/extension conditions. Avoid arbitrary timeouts and transient notices that disappear before users can perceive them. |
| AF16-A7 | Accessibility personas and separate accessibility modes can help designers address needs. | **Narrow; do not use as a substitute** | Include disabled people in research and usability testing, including people whose access needs intersect with the primary use context. A provisional persona can generate hypotheses but cannot stand in for disabled participants. Do not make essential functionality available only in a separate “accessibility mode”; inclusive defaults and compatibility with user-selected settings are preferable. |

## Current standards cross-check

1. **WCAG 2.2 SC 1.1.1 — Non-text Content (A):** non-text content needs an equivalent text alternative; controls/input components need a name describing their purpose.
2. **SC 1.4.1 — Use of Color (A), 1.4.3 — Contrast (Minimum) (AA), and 1.4.11 — Non-text Contrast (AA):** assess the applicable criterion and content type; the book's “80 percent” contrast option is not a WCAG metric.
3. **SC 2.1.1 — Keyboard (A) and 2.1.2 — No Keyboard Trap (A):** keyboard access is a task-level requirement, not merely the presence of shortcuts.
4. **SC 2.2.1 — Timing Adjustable (A):** most author-set time limits must be turn-off-able, adjustable to at least ten times the default, or extendable under the specified warning/extension conditions; defined exceptions apply.
5. **SC 2.2.2 — Pause, Stop, Hide (A):** applies to specified automatically moving/blinking/scrolling or auto-updating content; it is not a blanket ban on all motion.
6. **SC 2.3.1 — Three Flashes or Below Threshold (A):** the criterion uses a one-second period and flash thresholds; the book's older 2 Hz statement should not be used as a conformance test.
7. **SC 2.3.3 — Animation from Interactions (AAA):** non-essential interaction-triggered motion animation can be disabled. This is AAA, not AA.
8. **SC 4.1.2 — Name, Role, Value (A):** applicable UI components expose programmatically determinable name and role, and states/properties/values that users can set are programmatically settable with changes available to user agents.
9. **WCAG2ICT:** W3C guidance for applying WCAG 2 to non-web documents and software; use it to reason about native software while respecting platform-specific APIs and interaction models.

## Acceptance criteria for UDI-derived interfaces

- Every core task is completed using keyboard only; no keyboard trap; focus order and focus visibility are checked in the actual interface.
- Controls expose correct accessible names, roles, states and values through the target platform's accessibility tree; verify with at least one relevant screen reader per supported platform.
- OS text scaling, contrast, input and reduced-motion preferences are tested; content remains usable without forcing a separate accessibility mode.
- Meaning is not conveyed by color, sound, position or animation alone; provide appropriate textual/programmatic and modality alternatives.
- Contrast is measured against the applicable WCAG criterion and content category; never use the source's 80% figure as a substitute.
- Flashing is evaluated against SC 2.3.1's actual threshold test; qualifying auto-motion has pause/stop/hide controls; non-essential interaction animation has a disable path when targeting AAA or adopting the stronger product requirement.
- Each author-set timeout is inventoried and assessed against SC 2.2.1's actual options and exceptions; users can retain or recover their work where feasible.
- Disabled participants test representative tasks; personas and automated checkers are supplementary, not substitutes for user evidence.

## Primary references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/).
- W3C, [Guidance on Applying WCAG 2 to Non-Web Information and Communications Technologies (WCAG2ICT)](https://www.w3.org/TR/wcag2ict/).
- W3C WAI, [Understanding SC 2.2.1: Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html).
- W3C WAI, [Understanding SC 2.2.2: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html).
- W3C WAI, [Understanding SC 2.3.1: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html).
- W3C WAI, [Understanding SC 2.3.3: Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html).

## Limits and disposition

- This review covers the chapter's accessibility section and selected cross-cutting claims, not every claim in Chapter 16.
- Source text was compared using the supplied PDF's extracted text layer at physical pp. 427–431; this pass did not visually audit every figure or establish the exact supplied-file edition.
- WCAG is a web-content standard; WCAG2ICT is guidance for non-web software/documents. Native desktop/mobile implementations still require platform-specific testing.
- WAI Understanding documents explain criteria but are informative; WCAG 2.2 normative success criteria are the conformance basis.
- No human review state, reviewer, or owner acceptance was fabricated. The review manifest's claim-review state remains unchanged.
