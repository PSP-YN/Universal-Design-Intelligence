# Research Addendum — Accessibility, Content, Grid and Validation

Review status: targeted retrieval from the private 24-book corpus, cross-checked against current WCAG 2.2. This is a selected evidence synthesis, not an exhaustive review of any book. PDF locators are extracted page indices, not necessarily printed page numbers. EPUB locators identify spine sections.

## 1. Inclusive interaction and WCAG 2.2

### Source evidence
- *Inclusive Design for a Digital World*, Reginé M. Gilbert, PDF locator 204: an accessible-design toolkit emphasizes human-centered accessible design and navigability.
- Same source, locator 313: convenience is not equivalent to access; inclusive design is a core design requirement.
- Same source, locator 461: keyboard traps should be avoided and focus indicators made clear.
- *A Web for Everyone*, Sarah Horton and Whitney Quesenbery, locators 119, 141, 249 and 255: semantic structure, headings, labels and keyboard focus support navigation and task completion.

### Current standards cross-check
- WCAG 2.2 SC 2.4.11 Focus Not Obscured (Minimum), Level AA: a focused component must not be entirely hidden by author-created content.
- WCAG 2.2 SC 2.5.7 Dragging Movements, Level AA: functionality operated by dragging must also be achievable with a single pointer without dragging, unless dragging is essential or an exception applies.
- WCAG 2.2 SC 2.5.8 Target Size (Minimum), Level AA: pointer targets are at least 24 × 24 CSS px, subject to the criterion's spacing and other exceptions.
- WCAG 2.2 SC 2.4.13 Focus Appearance, Level AAA: where author-controlled focus indicators are used, the indicator has sufficient area (equivalent to a 2 CSS px perimeter) and at least 3:1 contrast between focused and unfocused pixels.

Primary references:
- https://www.w3.org/TR/WCAG22/
- https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance
- https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/

### Derived implementation rules
1. Keep keyboard focus visible, predictable and unobscured by sticky headers, drawers, dialogs, floating controls or scroll containers.
2. Every drag interaction needs a non-drag alternative such as move-up/down controls, a destination picker or keyboard-operable reorder actions.
3. Design pointer targets to meet 24 × 24 CSS px or document and verify a valid WCAG exception; aim larger where touch use and context warrant it.
4. Treat focus appearance as a designed state, not a browser-default afterthought. The AAA 2.4.13 threshold is a stronger target, not an AA requirement.
5. Do not use color alone for state, validation or focus communication.
6. Test real workflows with keyboard and assistive technology; automated axe results and semantic markup are necessary checks, not proof of usability.

### Validation
- Tab through every primary workflow and confirm logical order, visible focus, no keyboard trap and no focus hidden by sticky/overlay UI.
- Operate every drag-only feature using a single pointer without dragging and keyboard where applicable.
- Measure undersized pointer targets and inspect spacing exceptions rather than assuming a visually large icon has a large hit area.
- Test dialog open/close, route changes, sticky navigation and responsive drawers for focus visibility and restoration.
- Record WCAG criterion, affected component, test path, evidence and remediation for each failure.

## 2. Content design and UX writing

### Source evidence
- *Content Design*, Sarah Richards, EPUB locator `Introduction | index_split_010.html`: headings are important discovery and comprehension cues; front-loading headings helps people understand content quickly; vocabulary gathered from analytics and user discussions can inform headings.
- *Strategic Writing for UX*, Torrey Podmajersky: use the source's UX-writing patterns as task-level guidance; validate wording in actual interface states rather than treating copy as decoration.
- *About Face*, PDF locator 678: error messages should offer an actionable path to resolve the problem rather than merely announce failure.

### Derived implementation rules
1. Start with the user's task and information need, not the organization's preferred terminology.
2. Make headings specific and front-load the distinguishing words; headings should remain useful when scanned in a page outline.
3. Use familiar language from observed user vocabulary, then test it for ambiguity and comprehension.
4. Write labels as concise names for controls; put instructions next to the decision or input they explain.
5. Error messages should identify what happened, what the user can do next and (when useful) how to preserve entered work.
6. Distinguish empty, loading, success, warning, validation, permission and system-failure states; do not collapse them into generic messages.
7. Avoid promising future capability or outcomes the product cannot guarantee.

### Validation
- Run a headings-only scan: can a user predict each section's content?
- Test button and link labels out of surrounding context where practical.
- Ask representative users to explain important labels and error recovery in their own words.
- Verify content at narrow widths, 200% zoom and with realistic long names, translations and validation messages.

## 3. Typography and grid systems

### Source evidence
- *Thinking with Type*, Ellen Lupton, PDF locators 134, 140 and 144: typographic hierarchy organizes complex content; changes in size, weight, leading, style and column structure distinguish levels.
- Same source, locator 136: hierarchy and accessibility are explicitly connected.
- *Grid Systems in Graphic Design*, Josef Müller-Brockmann, PDF locators 61–63, 89, 94 and 138: grid construction begins with the problem and content; columns and grid fields establish consistent alignment and relationships.
- *Making and Breaking the Grid*, Timothy Samara, EPUB locators `Making the Grid | OEBPS/xhtml/05_Part01.xhtml` and `Breaking the Grid | OEBPS/xhtml/06_Part02.xhtml`: modular grids establish structure; deliberate departures are compositional decisions, not random exceptions.

### Derived implementation rules
1. Define a small type scale with clear semantic roles; do not use size alone to signal hierarchy.
2. Keep body text comfortable at actual device sizes and allow user zoom/reflow without clipping.
3. Use line length, line height, weight and spacing as a coordinated reading system.
4. Choose grid columns from content relationships and task priorities; do not force every page into the same rigid template.
5. Use responsive layout changes to preserve reading order and task priority, not merely shrink desktop columns.
6. Break alignment only when the exception creates a meaningful focal point or improves comprehension.
7. Validate grids with real data, long labels, mixed scripts and dense tables.

### Validation
- Inspect heading hierarchy and reading order with CSS disabled or in a document outline.
- Check typography at mobile, desktop, 200% zoom and with long/localized text.
- Check column alignment, content order and overflow at narrow, medium and wide viewports.
- Confirm that any grid exception has an explicit content or hierarchy rationale.

## 4. Performance as part of perceived usability

### Source evidence
- *Web Performance in Action*, Jeremy L. Wagner, PDF locators 56 and 103: loading and rendering time affect page performance; prioritizing above-the-fold rendering improves perceived speed.
- Same source, locators 90 and 218: CSS/script loading behavior can delay rendering.

### Derived implementation rules
1. Prioritize the content and controls needed for the user's first meaningful task.
2. Avoid unnecessary render-blocking scripts and styles; defer non-critical work.
3. Optimize images, fonts and third-party requests against measured user impact.
4. Use current metrics and browser tooling; do not treat this older book's historical tooling or metrics as current authority.
5. Design explicit loading, partial-data, offline and retry states where network dependence exists.

### Validation
- Measure current Core Web Vitals and real-user performance where available.
- Test on constrained network/CPU profiles and with cache disabled.
- Verify that critical content and primary actions appear before non-essential effects.
- Confirm that loading states do not shift layout or obscure keyboard focus.

## 5. Customer discovery is not interface validation

### Source evidence
- *The Mom Test*, Rob Fitzpatrick, PDF locators 56, 75, 82, 98 and 106: the selected passages emphasize grounded customer conversations, avoiding framing that distorts responses and interpreting customer statements carefully.
- *Lean UX*, Jeff Gothelf and Josh Seiden, EPUB section `15. Feedback and Research | OEBPS/ch15.xhtml`: customer interviews and feedback are part of iterative product learning.

### Derived implementation rules
1. Ask about recent, concrete behavior and workarounds rather than asking whether someone likes an idea.
2. Avoid leading questions and praise-seeking prompts.
3. Separate observed behavior, direct quotation, interpretation and product hypothesis in research notes.
4. Customer discovery helps identify problems and assumptions; it does not replace usability testing of a working interface.
5. For usability sessions, give participants realistic tasks and observe completion, errors, hesitation and recovery without coaching them through the UI.

### Validation
- Keep a traceable link from finding to evidence, insight, design decision and follow-up test.
- Record disconfirming evidence and unresolved uncertainty.
- Do not convert a small convenience sample into a universal user claim.

## Application boundary

These rules are design and engineering heuristics grounded in selected passages and current standards. They do not establish that a product is accessible, usable, fast or effective. Those claims require implementation inspection and testing with representative users and environments.
