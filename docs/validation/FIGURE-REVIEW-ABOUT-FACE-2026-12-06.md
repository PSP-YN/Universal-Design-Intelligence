# Selected Figure Review — About Face, Fourth Edition

**Review date:** 2026-12-06  
**Method:** Rendered and visually inspected 12 selected PDF pages from Chapters 17–21, including a contact sheet and full-resolution inspection of pages 445, 456, 520, 672 and 681.  
**Scope:** Selected examples and diagrams only. This is not a complete visual audit of all 21 chapters or every figure in the book.

## Selected pages and findings

| PDF page | Printed page | Chapter / figure | Visual review |
|---:|---:|---|---|
| 445 | 415 | 17-1 — Lightroom alignment grid | The screenshot clearly demonstrates aligned control groups and content panes. The adjacent text proposes a 4-pixel atomic grid unit. Preserve the alignment principle; do not treat 4 px as a universal modern spacing token or assume right-aligned labels are always less scannable. |
| 456 | 426 | 17-6 — Google Finance comparison chart | The line chart makes relative trends and correlation easier to compare across time. The source example is from 2013–2014. Current chart guidance should add accessible series labels, data context/source, keyboard/hover alternatives and a table or textual equivalent; color alone should not distinguish series. |
| 472 | 442 | 18-1 — Outlook multipane application | The screenshot illustrates an index/list pane, content pane and related task panes. It supports keeping related context visible, but the exact desktop chrome and panel layout are product- and platform-specific. |
| 493 | 463 | 18-12/18-13 — docked palettes and sidebars | The examples show how persistent modeless controls can replace repeated dialogs. The pattern is useful where properties are closely related to the active work; a crowded sidebar can still consume content space and create discoverability problems. |
| 520 | 490 | 18-20 — drag threshold / debounce | The diagram explains why a click-selection should not become a drag after a tiny pointer movement. The prose describes a 3-pixel threshold in each direction; the diagram depicts a 6-pixel-wide/high total uncommitted zone. Treat this as an illustration, not a universal threshold: device pixel ratio, pointer type, user motor ability and OS settings matter. Provide non-drag alternatives. |
| 543 | 513 | 19-4 — iPad Mail index/content panes | The tablet screenshot shows a persistent index pane alongside content. The principle is preserving context on larger displays; the specific device and navigation chrome are historical. |
| 577 | 547 | 19-35 — mobile search/filter comparison | The Amazon example exposes a poor refinement flow that hides options until a department is chosen; OpenTable and Yelp examples make filtering more visible. The useful lesson is to expose active filters, support multiple refinements and preserve result context—not to copy these dated apps. |
| 616 | 586 | 20-13 — responsive newspaper breakpoints | The same publication is reflowed across desktop, tablet and phone. This demonstrates content adaptation, but the exact breakpoints are from a 2014 site. Derive breakpoints from content/task constraints and validate current devices rather than reusing those widths. |
| 624 | 594 | 21-4 — cross-platform checkboxes | The examples show varied visual treatments across Windows, macOS, Android and iOS. The chapter correctly notes that shape is a learned convention, not an intrinsic quality. Preserve semantic checkbox behavior and clear checked state; do not infer behavior from shape alone. |
| 643 | 613 | 21-21 — synthesizer dials and sliders | The screenshot illustrates dense, spatially organized controls for a domain where users recognize physical mixing-board conventions. It is not a universal model for numeric input: use dials/sliders for continuous relative adjustment and provide precise values/keyboard alternatives where accuracy matters. |
| 672 | 642 | 21-33 — deliberately insulting error message | The intentionally abusive dialog makes the source's point about blame and user dignity. Never reproduce this copy or tone. Error messages should explain the issue, preserve user agency and provide a concrete recovery path. |
| 681 | 651 | 21-38 — routine delete confirmation | The Windows dialog asks for confirmation before moving a file to the Recycle Bin. The adjacent text argues that routine confirmations cause habituation. The lesson is context-dependent: recoverable deletion may not need a modal, but irreversible deletion, external publication, permission changes and other consequential actions still need explicit authorization or a deliberate safeguard. |

## Cross-figure conclusions

1. **Patterns are principles plus context, not screenshots to clone.** The book's examples are mostly Windows, macOS, iOS and web products from 2013–2014. Treat them as historical evidence of the interaction idea, not current platform guidance.
2. **Numeric heuristics need validation.** The 4-pixel grid and drag-threshold examples are explanatory heuristics. Use current design tokens, device-independent units, pointer settings and usability evidence; do not turn them into hard-coded global rules.
3. **Accessibility is a behavior property.** A visual screenshot cannot establish keyboard operation, screen-reader semantics, focus order, contrast, touch-target size or error announcements. These require separate implementation and user testing.
4. **Charts must preserve context.** Comparisons and multiple variables are valuable, but charts need source, units, clear series identity and accessible alternatives. A visual trend alone is not sufficient evidence.
5. **Modeless controls are not automatically better.** Sidebars and palettes reduce dialog switching when they are tightly related to the active task. They can become clutter if the working set is not prioritized.
6. **Gesture thresholds must be inclusive.** Drag debounce protects against accidental movement, but a single pixel threshold is not universal across touch, mouse, pen, high-DPI displays and different motor abilities. Essential actions need alternatives to drag.
7. **Error and confirmation patterns need consequence analysis.** Avoid blaming users and avoid habituating them with routine confirmations. Preserve explicit approval for genuinely high-impact or irreversible actions; use undo/recovery for low-risk reversible operations.

## Coverage limitations

- Only the 12 pages listed above were visually inspected. Chapters 1–16 have not received systematic figure review, and not every figure in Chapters 17–21 was examined.
- This is not an accessibility audit of the historic products shown. Source screenshots cannot establish underlying markup, keyboard behavior, assistive-technology output or current platform conformance.
- The source is a 2014 edition. Product names, interfaces, OS conventions and numerical examples are dated.
- No `figure_review`, `source_text_review` or `claim_review` manifest state was changed. The manifest continues to represent human/editor review and acceptance, not assistant-assisted inspection.

## Next actions

1. Continue selected figure inspection for chapters with the highest risk of screenshot-driven misinterpretation, especially accessibility, mobile navigation, dialogs and data-entry patterns.
2. Have the owner/editor review this report and record any corrections in the review manifest.
3. Conduct claim-level review against current primary standards and platform documentation before turning historical recommendations into implementation rules.
