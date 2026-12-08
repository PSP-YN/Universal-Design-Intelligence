# Claim Review — A Web for Everyone: Easy Interaction

**Review date:** 2026-12-06  
**Source passages:** supplied *A Web for Everyone* PDF, physical pp. 88–103 (printed pp. 69–84), with Chapter 5 opener/contents at physical p. 84.  
**Review type:** assistant-assisted comparison of extracted source text against current W3C normative criteria and WAI implementation guidance. This is not independent human editorial acceptance.

## Claim decisions

| ID | Synthesis claim | Source evidence | Assessment | Required wording / implementation constraint |
|---|---|---|---|---|
| C1 | Prefer identifiable native controls; use ARIA for complex/custom interactions | PDF pp. 88–90 describes links, buttons, labels, accordion state and alert messages; pp. 90–91 warns to exhaust standard technologies before non-standard formats | **Retain; strengthen** | Prefer native HTML semantics and built-in behavior. ARIA adds or modifies exposed semantics; it does not supply interaction behavior. Custom ARIA widgets must implement the keyboard behavior and focus management appropriate to their pattern. Avoid unnecessary or conflicting ARIA. |
| C2 | All functionality should work from the keyboard, with logical order and visible focus | PDF pp. 91, 96–97, 102–103 discusses focus tracking, keyboard support, focus order and WCAG 2.0 SC 2.4.7 | **Retain; update standard references** | WCAG 2.2 SC 2.1.1 requires keyboard operation except for underlying path-dependent functions. SC 2.4.7 requires a visible focus indicator. SC 2.4.11 adds an AA requirement that author-created content must not entirely hide the focused component. Test focus order, escape from widgets, dialogs, sticky headers/footers and overlays. |
| C3 | Controls should be large and sufficiently separated to reduce precision demands | PDF pp. 92 and 97–98 recommends large click/grab/tap/drop targets, spacing and minimizing fine-motor precision | **Retain; quantify carefully** | WCAG 2.2 SC 2.5.8 requires pointer targets of at least 24 × 24 CSS px, subject to its defined spacing, equivalent, inline, user-agent and essential exceptions. Do not misstate 24 px as a universal touch comfort target or as a keyboard criterion. Larger targets, including 44 × 44 CSS px, can be a stronger product usability target; that is not the SC 2.5.8 minimum. |
| C4 | Avoid requiring drag-only interaction and let users control motion/media | PDF pp. 92 and 99 advises forgiving controls, user control over movement and avoiding autoplay | **Retain; separate two requirements** | WCAG 2.2 SC 2.5.7 requires a single-pointer alternative that does not require dragging unless dragging is essential or user-agent controlled. Keyboard equivalence alone does not satisfy this pointer criterion. Evaluate keyboard access separately under SC 2.1.1. Autoplay/motion needs separate review against applicable pause, stop, hide and animation criteria; the source's broad advice is not itself a complete conformance test. |
| C5 | Input errors should be communicated accessibly and users should be able to correct them | PDF pp. 90, 93–94 and 100–103 covers programmatic error announcements, errors near fields, text feedback, review/edit/confirmation and correction guidance | **Retain; make criteria explicit** | WCAG 2.2 SC 3.3.1 requires detected input errors to identify the item and describe the error in text. SC 3.3.2 requires labels or instructions for inputs. SC 3.3.3 requires known correction suggestions unless they would jeopardize security or purpose. Programmatic association and announcement may involve SC 1.3.1, 4.1.2 and, for status messages that do not move focus, 4.1.3. Do not require every error to be inline; W3C permits different presentations if the error is textually conveyed. |

## Current standards cross-check

1. **WCAG 2.2 SC 2.1.1 — Keyboard (Level A):** all functionality must be operable through a keyboard interface, except where the underlying function requires path-dependent input.
2. **WCAG 2.2 SC 2.4.7 — Focus Visible (Level AA):** keyboard-operable interfaces need a mode where the focus indicator is visible. The source's 2014-era discussion remains relevant but must be evaluated against current browser, component and overlay behavior.
3. **WCAG 2.2 SC 2.4.11 — Focus Not Obscured (Minimum) (Level AA):** author-created content must not entirely hide the component receiving focus. Sticky headers/footers and overlays are common failure sources. This criterion evaluates the focused component, not simply the focus ring.
4. **WCAG 2.2 SC 2.5.8 — Target Size (Minimum) (Level AA):** pointer target size is at least 24 × 24 CSS px unless one of the criterion's exceptions applies. The spacing exception uses a 24 CSS px diameter circle centered on the undersized target; it is not a generic margin rule.
5. **WCAG 2.2 SC 2.5.7 — Dragging Movements (Level AA):** functionality operated by dragging must also be achievable with a single pointer without dragging, unless an exception applies. W3C explicitly distinguishes this from keyboard equivalence.
6. **WCAG 2.2 SC 3.3.1, 3.3.2 and 3.3.3:** detected errors must be identified and described in text; inputs require labels/instructions; known correction suggestions must be provided unless security or purpose would be jeopardized.
7. **W3C ARIA guidance:** use native HTML where it already provides the required semantics and behavior. ARIA roles/states do not automatically create keyboard behavior. A custom role is a behavioral promise; implementing the widget's keyboard interaction is the author's responsibility.

## Primary references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/).
- W3C WAI, [Understanding SC 2.4.7: Focus Visible](https://www.w3.org/WAI/WCAG21/Understanding/focus-visible.html).
- W3C WAI, [Understanding SC 2.4.11: Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum).
- W3C WAI, [Understanding SC 2.5.7: Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements).
- W3C WAI, [Understanding SC 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum).
- W3C WAI, [Understanding SC 3.3.1: Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification).
- W3C WAI, [Understanding SC 3.3.2: Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions).
- W3C WAI, [Understanding SC 3.3.3: Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html).
- W3C, [Using ARIA](https://www.w3.org/TR/using-aria/); WAI, [ARIA Authoring Practices Guide — Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/).

## Acceptance criteria for UDI-derived interaction components

- Use native HTML controls when they provide the required semantics and behavior; document the reason when a custom widget is necessary.
- For every custom widget, specify role, accessible name, state, keyboard interaction, focus entry/exit and focus restoration; verify behavior with keyboard and assistive technology.
- Confirm every keyboard-operable control has a visible focus indicator and that sticky or layered content does not entirely obscure focused controls.
- Measure pointer target geometry in CSS pixels and document any SC 2.5.8 exception; separately choose larger touch targets where the product context warrants them.
- For every drag interaction, provide and test a single-pointer non-drag alternative; test keyboard operation independently.
- For invalid input, identify the field and describe the error in text, provide known correction guidance, associate messages programmatically and verify announcement behavior without assuming focus should always move.
- Test real tasks with keyboard-only operation, screen readers, zoom and relevant alternative input methods; automated checks are diagnostic evidence, not proof of usability.

## Limits / disposition

- The source's WCAG 2.0 mapping is historical. This review cross-checks selected Chapter 5 claims against WCAG 2.2; it is not a full accessibility audit of the source, any product, or all UDI synthesis claims.
- Source evidence is from the supplied PDF text layer at the physical page ranges above; this pass did not visually inspect every Chapter 5 figure or independently establish the exact book edition.
- WAI-ARIA APG is implementation guidance, not a normative conformance standard; the WCAG success criteria remain the normative basis for the stated conformance checks.
- No manifest human-review state was changed. Exact source edition provenance and human editorial acceptance remain open.
