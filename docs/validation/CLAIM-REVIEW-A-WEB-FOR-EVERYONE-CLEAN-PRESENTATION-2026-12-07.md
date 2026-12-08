# Claim review — A Web for Everyone, Chapter 7: Clean Presentation

**Date:** 2026-12-07  
**Review type:** assistant-assisted, selected-claim comparison  
**Source:** Sarah Horton and Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (2014), supplied PDF, physical pp. 124–141 (printed pp. 105–122); chapter opener at physical p. 122 (printed p. 103). The supplied text layer and printed folios were cross-checked.  
**Decision vocabulary:** retain, qualify, or reject as a universal rule. This is not human editorial acceptance or a product conformance assessment.

## Claim decisions

### 1. Clean visual hierarchy and reduced clutter help people perceive structure and task relevance
- **Source locator:** physical pp. 124–126 (printed pp. 105–107), “How Clean Presentation Supports Accessibility,” “Design simply” and “Minimize distracting clutter.”
- **Source claim:** purposeful hierarchy, alignment, whitespace and restraint make relationships and importance easier to understand; unnecessary motion and clutter compete with task content.
- **Decision:** **Retain with qualification.** Clarity and reduced distraction are sound design goals, but “simple” is not a measurable universal aesthetic and should not justify hiding important functionality, removing useful context or flattening complex tasks. Density must be judged against task, audience and content.
- **Current cross-check:** WCAG 2.2 SC 1.3.1 (Info and Relationships), 1.3.2 (Meaningful Sequence), 2.4.6 (Headings and Labels) and 1.4.1 (Use of Color) address encoded relationships, sequence, labels and redundant cues; they do not prescribe minimalism or a specific visual style.
- **Acceptance tests:** primary tasks and next actions are discoverable; visual groups have corresponding semantic relationships where applicable; heading labels describe their topics; essential controls remain available; the interface remains understandable with styles disabled or changed.

### 2. Responsive layout is not just a mobile breakpoint; it must preserve content and function under user-controlled resizing
- **Source locator:** physical pp. 127–130 (printed pp. 108–111), “Design for customization of the display” and “Designing Responsive Layouts Using a Flexible Grid.”
- **Source claim:** flexible proportions and one adaptable content system are more resilient than fixed layouts; the user’s browser and operating-system settings should remain effective.
- **Decision:** **Retain and update.** Responsive design is a useful implementation approach, not proof of accessibility by itself. A layout can fit a phone while still clipping enlarged text, hiding controls, changing reading order or requiring two-dimensional scrolling. Conversely, WCAG reflow is a content requirement, not a mandate to use a particular CSS framework or breakpoint strategy.
- **Current cross-check:** WCAG 2.2 SC 1.4.4 (Resize Text, AA) requires text to resize to 200% without loss of content or functionality. SC 1.4.10 (Reflow, AA) requires content to work without two-dimensional scrolling at a 320 CSS-pixel width for vertically scrolling content, subject to the criterion’s two-dimensional-content exceptions. SC 1.3.4 (Orientation, AA) prohibits restricting display to a single orientation unless essential.
- **Acceptance tests:** test 200% text resize and 400% browser zoom; at the equivalent 320 CSS-pixel viewport, ordinary content reflows without loss or horizontal page scrolling; exceptions such as data tables or maps are scoped to the genuinely two-dimensional content; controls and actions remain reachable; orientation is not locked without an essential reason.

### 3. User display preferences should not be overridden or made dependent on a site-specific “accessibility mode”
- **Source locator:** physical pp. 127–130 (printed pp. 108–111), browser customization and user-controlled presentation.
- **Source claim:** users arrive with browser, operating-system and assistive-technology settings already configured; a site should be flexible enough to respect them.
- **Decision:** **Retain with qualification.** Respect browser zoom, text scaling, contrast and platform preferences where applicable. Site-level controls can be useful additions, but they must not be the only way to access a readable presentation or interfere with user-agent settings. A single “high contrast” theme cannot represent every individual need.
- **Current cross-check:** WCAG 2.2 SC 1.4.4, 1.4.10 and 1.4.12 (Text Spacing, AA) establish measurable outcomes for resizing, reflow and user overrides; the latter tests that content remains available when specified text-spacing values are applied, not that authors must use those exact values by default.
- **Acceptance tests:** browser zoom and text resizing work without clipping or overlap; user text-spacing overrides do not hide content or controls; custom themes do not disable native high-contrast behavior; optional site preferences are additive, discoverable and reversible.

### 4. Information hierarchy needs both visual grouping and programmatic structure
- **Source locator:** physical pp. 132–134 (printed pp. 113–115), “Design content for easy comprehension,” plain-language presentation checklist and contrast section.
- **Source claim:** break dense content into meaningful sections; use headings, lists, tables and semantic grouping to encode relationships rather than relying only on appearance.
- **Decision:** **Retain.** Visual whitespace and alignment help sighted readers, while semantic structure makes relationships available to assistive technology and alternative presentations. Semantic markup must match actual content relationships; adding landmarks or headings indiscriminately can create noise.
- **Current cross-check:** WCAG 2.2 SC 1.3.1 (Info and Relationships, A), 1.3.2 (Meaningful Sequence, A) and 2.4.6 (Headings and Labels, AA). The book’s heading examples should be interpreted using current HTML semantics and the actual document outline, not its historical HTML/ARIA examples as current implementation authority.
- **Acceptance tests:** heading hierarchy reflects content structure; lists and tables use appropriate native semantics; related controls are programmatically grouped and labelled; reading order remains meaningful when CSS layout changes; screen-reader landmark and heading navigation is useful rather than redundant.

### 5. Contrast requirements are quantitative and apply beyond a grayscale or visual “looks readable” check
- **Source locator:** physical pp. 134–136 (printed pp. 115–117), foreground/background contrast and Figure 7.3.
- **Source claim:** distinguish foreground from background with sufficient contrast; color hue alone is not a reliable contrast measure; texture/image backgrounds make legibility harder.
- **Decision:** **Retain and update.** Grayscale inspection is a useful heuristic but not a conformance test. WCAG uses relative-luminance contrast ratios, not a subjective visual check. Text and meaningful non-text controls/graphics have different criteria; state, focus and component boundaries also need review.
- **Current cross-check:** WCAG 2.2 SC 1.4.3 (Contrast Minimum, AA): 4.5:1 for normal text and 3:1 for large text, with defined exceptions. SC 1.4.11 (Non-text Contrast, AA): 3:1 for visual information needed to identify UI components/states and meaningful graphical objects against adjacent colors. SC 1.4.1 (Use of Color, A) means color is not the only visual means of conveying information.
- **Acceptance tests:** calculate text contrast for actual foreground/background pairs; verify component boundaries and meaningful graphics separately; check hover, focus, disabled and selected states; status and charts use redundant cues; do not treat grayscale viewing or a single automated scan as complete validation.

### 6. Typography and spacing are contextual design variables, not universal font prescriptions
- **Source locator:** physical pp. 136–139 (printed pp. 117–120), visual/semantic space, line spacing and typography.
- **Source claim:** whitespace, line-height, readable type and restrained emphasis help people track and distinguish content.
- **Decision:** **Retain the goals; reject the implied universal font recipe.** The source’s broad preference for sans-serif faces and specific typeface examples should not be turned into a universal rule for dyslexia or low vision. Individual reading preferences vary, and typography evidence is contextual. More important is allowing users to resize and override spacing without losing content.
- **Current cross-check:** WCAG 2.2 SC 1.4.12 (Text Spacing, AA) requires no loss of content or functionality when users set line height to at least 1.5 times font size, paragraph spacing to at least 2 times font size, letter spacing to at least 0.12 times font size and word spacing to at least 0.16 times font size. These are override test values, not mandatory default design tokens. SC 1.4.4 covers text resizing.
- **Acceptance tests:** user text-spacing overrides preserve content, controls and layout; no fixed-height text containers clip enlarged content; typeface choices are tested with intended readers and real content; avoid relying on font family alone as an accessibility intervention.

## Standards interpretation

- WCAG 2.2 is the normative web-content standard. Its Understanding documents explain criteria but are informative, not additional normative requirements.
- The chapter maps to WCAG 2.0 and includes historical web examples. Its contrast, resize-text and image-of-text references have been updated against WCAG 2.2. SC 1.4.8 Visual Presentation is Level AAA; do not present its text block preferences as AA requirements. The Level AA text-spacing criterion is an override-resilience test, not a prescription for default line-height or paragraph-spacing tokens.
- Responsive breakpoints, flexible grids, semantic HTML patterns and typography choices are implementation/design techniques; none alone establishes WCAG conformance.

## Source and standards references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), especially SC 1.3.1, 1.3.2, 1.3.4, 1.4.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 1.4.12 and 2.4.6.
- W3C WAI, [Understanding SC 1.4.10: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow).
- W3C WAI, [Understanding SC 1.4.4: Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text).
- W3C WAI, [Understanding SC 1.4.3: Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum).
- W3C WAI, [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/), which identifies Understanding documents as informative rather than normative.

## Scope, limitations and disposition

- Six selected claim areas were compared against the supplied PDF text layer; this is not a line-by-line review of the full chapter or a complete visual audit of its figures.
- The supplied source is from 2014. Historical browser, responsive-design and typography examples are not treated as current browser compatibility evidence.
- No product implementation, zoom/reflow workflow, screen-reader workflow or user study was tested. Acceptance criteria above are proposed tests, not passed results.
- This is the seventh assistant-assisted CORE-07 pilot. The review manifest’s human claim-review states remain not_started; reviewer, date and owner acceptance are not fabricated.
