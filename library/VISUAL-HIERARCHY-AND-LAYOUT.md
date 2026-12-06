# Visual Hierarchy and Layout — Field Guide

**Type:** Applied cross-source synthesis  
**Scope:** Interface screens, websites, product pages, dashboards, documents and presentations  
**Evidence boundary:** This guide operationalizes the visual-craft and typography notes already in this repository. It is not a substitute for the source books, user research, or testing the actual artifact.

## 1. The design problem

A layout is successful when people can identify what the artifact is, understand the relative importance of its content, find the next useful action, and read or scan it under realistic conditions. Visual polish without comprehension is not quality.

Treat hierarchy as an information architecture problem expressed visually. Before adjusting font sizes or colors, establish:
- the primary user task and context;
- the one most important message or decision;
- supporting information and its relationship to that message;
- actions, their consequence and priority;
- content that can be deferred, collapsed or removed.

If everything is emphasized, nothing is emphasized.

## 2. Build hierarchy in this order

1. **Meaning:** group content by user purpose, not by the database or organization chart.
2. **Structure:** define regions, sequence, grouping and reading path.
3. **Emphasis:** assign relative visual weight to primary, secondary and tertiary content.
4. **Typography:** establish roles for display, heading, body, label and supporting text.
5. **Spacing:** use consistent relationships to show grouping and separation.
6. **Color and surface:** reinforce meaning and state; do not make color the only signal.
7. **Detail:** refine borders, shadows, icons, illustration and motion only when they clarify structure or feedback.

Do not start with gradients, shadows, decorative cards or a fashionable component library.

## 3. Practical hierarchy model

| Role | Purpose | Typical treatment |
|---|---|---|
| Primary | Page purpose, key result or main task | Strongest placement and clear heading |
| Secondary | Main sections and important supporting information | Consistent section headings and grouping |
| Tertiary | Labels, metadata, helper information | Lower emphasis but readable |
| Action | What can be done next | Clear verb, visible affordance and consequence |
| State | Loading, selected, warning, success or error | Text plus appropriate icon/shape/color treatment |

The treatment is relative, not a fixed font-size recipe. A primary action is not automatically the brightest element if the page's primary purpose is to communicate a critical status.

## 4. Layout and grid decisions

- Choose a grid that reflects content relationships and expected viewport sizes.
- Align elements that users should perceive as belonging together.
- Use whitespace to distinguish groups; spacing within a group should normally be tighter than spacing between groups.
- Keep line length appropriate to the typeface, language and reading context; validate actual rendered text rather than assuming a universal character count.
- Avoid equal-width cards when content importance or content length differs materially.
- Prefer content-driven height. Fixed heights are risky for localization, zoom, user text scaling and dynamic content.
- On narrow screens, re-evaluate priority and sequence. Do not merely shrink a desktop composition.
- Use responsive constraints and intrinsic layout where possible; do not encode every viewport as a separate pixel-perfect page.

## 5. Typography as interface structure

Define a small, coherent type system:
- display: rare, high-level communication;
- page and section headings: navigation through content;
- body: sustained reading;
- label: identify controls and data;
- supporting: metadata and helper information;
- code/numeric: only where the content benefits from distinct treatment.

Check actual font metrics, weight availability, script coverage, line-height, wrapping, punctuation and fallback behavior. A type scale is a starting system, not proof of readability. Test Kannada and other required scripts with real content; Latin-only mock copy cannot validate multilingual typography.

Avoid:
- too many unrelated font families or weights;
- long passages in all caps;
- low-contrast small text;
- using thin weights to create hierarchy;
- truncating essential labels without an accessible way to inspect the full value.

## 6. Color, contrast and surface

Use semantic roles rather than assigning meaning to arbitrary hex values:
- foreground/background;
- muted/supporting text;
- interactive/action;
- selected/focus;
- success, warning, danger and information.

A palette is not an accessibility test. Measure contrast for the actual foreground/background pair and state, including hover, focus, disabled, selected and dark themes. Communicate status with text or another non-color cue. Check adjacent component boundaries and focus indicators as well as body text.

Use elevation, borders and background changes consistently. If every element is a card, the page loses meaningful grouping. Shadows should not be the only indication of interactivity.

## 7. Responsive and adaptive review

Review at minimum:
- narrow mobile width around 320–360 CSS px;
- common mobile width around 390–430 CSS px;
- tablet or intermediate width;
- desktop width;
- 200% zoom and text enlargement where supported;
- long labels, translated strings, empty data and unusually large values.

Look for horizontal page overflow, clipped controls, reordered reading sequences, touch targets that are too small, hidden actions, sticky elements covering content, and modals that cannot scroll.

## 8. Common failure modes

| Failure | Why it fails | Better response |
|---|---|---|
| Everything in a card | Removes hierarchy and adds visual noise | Group only related content |
| Oversized hero with vague copy | Consumes space without clarifying task or value | State audience, outcome and next step |
| Tiny muted metadata | Makes supporting information inaccessible | Preserve readable size and contrast |
| Color-only status | Excludes users who cannot distinguish the color | Add text, icon or shape |
| Fixed-height content panels | Breaks with real data and localization | Use intrinsic sizing and overflow rules |
| Desktop scaled down | Produces cramped mobile layouts | Reprioritize and restructure |
| Decorative animation | Competes with the task and can trigger motion sensitivity | Use motion only for meaningful transition or feedback |

## 9. Review checklist

- [ ] The page purpose is clear without studying the whole screen.
- [ ] The primary task or message is visually dominant for a reason.
- [ ] Related information is grouped; unrelated information is separated.
- [ ] Heading levels reflect content structure, not just visual size.
- [ ] Body text, labels and supporting text remain readable.
- [ ] Focus, selected, error and status states are visible and not color-only.
- [ ] Layout survives real content, long strings, zoom and localization.
- [ ] Mobile hierarchy is intentionally designed.
- [ ] Decorative elements do not compete with comprehension.
- [ ] The rendered artifact has been reviewed at target viewports.

## 10. Source trail

Use these repository notes for deeper source-specific evidence:
- [Visual craft chapter notes](../research/notes/VISUAL-CRAFT-CHAPTER-NOTES.md)
- [Typography and grid detail notes](../research/notes/TYPE-AND-GRID-DETAIL-NOTES.md)
- [Refactoring UI targeted notes](../research/notes/REFRACTORING-UI-CHAPTER-NOTES.md)
- [Current CSS standards cross-check](../research/notes/CURRENT-CSS-STANDARDS-CROSSCHECK.md)
- [Accessibility and frontend engineering notes](../research/notes/ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md)
- [Editorial quality standard](EDITORIAL-QUALITY-STANDARD.md)

**Use this guide as a review framework, not as a universal visual formula.** The right hierarchy depends on user goals, content, culture, device, environment and evidence from evaluation.
