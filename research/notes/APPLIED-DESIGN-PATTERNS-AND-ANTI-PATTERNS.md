# Applied Design Patterns and Anti-Patterns

**Status:** Cross-source synthesis draft, checked 2026-12-06. This is a practical decision aid for the owner's projects, not a universal component catalogue. Each pattern is conditional: validate it against the audience, task, platform and real usage evidence.

## How to use this reference

1. Define the user, task, context, risk and success measure.
2. Select a pattern because it reduces a specific barrier or supports a specific decision.
3. Specify behavior, content, states, semantics, accessibility and recovery before visual polish.
4. Prototype the riskiest interaction and test it with representative users.
5. Record evidence, trade-offs, limitations and the conditions under which the pattern should not be used.

A pattern is not validated merely because it is familiar, present in a design system or passes an automated scan.

## 1. Information architecture and navigation

### Use when
People need to understand a content space, locate information, move between related tasks or recover their place in a multi-step journey.

### Pattern
- Organize content around user tasks and mental models, not internal department names or database structures.
- Use labels that users can predict; test category names and groupings with representative participants.
- Keep a stable global navigation model, a clear page title, a meaningful heading hierarchy and a visible current location.
- Offer multiple complementary paths where useful: navigation, contextual links, search and task-specific shortcuts.
- Provide skip links, landmarks and logical keyboard/focus order; ensure the DOM order supports the intended reading sequence.
- Keep navigation shallow enough to scan, but do not flatten distinct concepts into one overloaded menu.

### Avoid
- Department-first navigation that exposes the organization's org chart.
- Icon-only navigation without accessible names.
- Hidden navigation that makes location and available choices difficult to discover.
- Visual reordering that conflicts with reading and focus order.
- Multiple competing labels for the same destination.

### Validate
- Tree-test findability and first-click accuracy.
- Task completion, backtracking, dead ends and time-to-destination.
- Screen-reader landmark and heading navigation, keyboard reachability and focus visibility.
- Whether users can recover after following a wrong path.

## 2. Onboarding and first-use guidance

### Use when
A product introduces unfamiliar concepts, permissions, setup, complex workflows or a new interaction model.

### Pattern
- Let users reach the core value quickly; request only information and permissions needed for the next meaningful task.
- Explain why a permission is needed, what data or capability it enables, and what happens if the user declines.
- Prefer progressive disclosure and contextual guidance over a long front-loaded tour.
- Make examples, defaults and first actions reversible where possible.
- Show progress only when it reflects real progress; preserve entered data across interruption and recovery.
- Offer a clear way to revisit help and change setup choices.

### Avoid
- Forced tours that block exploration.
- Permission prompts before their value is understandable.
- Dark patterns, false urgency, preselected paid options or manipulative opt-outs.
- Treating onboarding completion as proof of user comprehension.

### Validate
- Time to first successful task, setup abandonment and help requests.
- Comprehension of permissions, data use and next steps.
- Whether users can skip, pause, resume and undo setup choices.

## 3. Forms and data entry

### Use when
Users must provide structured information, make consequential choices or complete a multi-step task.

### Pattern
- Use native controls with explicit labels, appropriate input types, autocomplete tokens and semantic grouping.
- Ask only for data needed for the stated task; explain unusual or sensitive requests.
- Put instructions before the control they explain. Mark required/optional status clearly and consistently.
- Validate at a useful time; preserve valid entries after an error and identify the field, problem and correction.
- Provide an error summary for long forms and link summary items to the corresponding controls.
- Use input masks only when they reduce errors without obstructing paste, assistive technology or international formats.
- For multi-step forms, show meaningful progress, allow review/editing, preserve state and explain what is saved.
- Validate again on the server; browser validation is a usability aid, not a security boundary.

### Avoid
- Placeholder-only labels.
- Clearing the entire form after one invalid field.
- Generic “Something went wrong” errors when a specific correction is possible.
- Disabling paste or password managers without a compelling, tested reason.
- Time limits without a justified need and a way to extend or recover.

### Validate
- Completion and error rates by field, correction time and abandonment.
- Keyboard and screen-reader label/error association.
- Zoom/reflow, mobile keyboard, autofill and paste behavior.
- Server-side rejection, duplicate submission and interrupted-session recovery.

## 4. Search, filtering and empty states

### Use when
The content set is too large for navigation alone or users know what they are looking for by term, attribute or constraint.

### Pattern
- Place search where users expect it and use a visible label or accessible name.
- Support common language and likely synonyms; communicate scope and search behavior.
- Preserve the query and filters when users open a result and return.
- Make active filters visible, removable and shareable when that helps the task.
- Distinguish no query, no results, loading, offline and failed search states.
- In no-result states, explain what was searched and offer specific recovery: edit query, remove a filter, broaden scope or browse categories.
- Rank by relevance to the stated task; expose sorting when users have a meaningful alternate objective.

### Avoid
- Empty result screens with no recovery path.
- Silent filter combinations that hide all results.
- Treating network failure as “no results.”
- Resetting user input on navigation or transient errors.

### Validate
- Query success, zero-result rate, refinement behavior and result relevance.
- Filter removal and keyboard interaction.
- State distinction under latency, offline mode and server failure.

## 5. Dashboards and data visualization

### Use when
A person must monitor a system, detect change, compare groups or decide what action to take from multiple measures.

### Pattern
- Start with the decision, not the chart type. State the question and the action the information should support.
- Give each metric a definition, unit, grain, time window, owner and freshness indicator.
- Show the most decision-relevant signal first; make context and detail available without hiding the overview.
- Choose encodings that fit the comparison: position/length for precise comparison, lines for trends, and parts-of-whole only when categories are mutually exclusive and totals are meaningful.
- Use direct labels, meaningful axes, units, baselines and annotations. Do not rely on color alone.
- Make uncertainty, missing data, delayed refresh and outliers visible.
- Provide an accessible text/table equivalent for important values and trends.
- Separate descriptive monitoring from causal claims; correlation is not an explanation.

### Avoid
- Decorative gauges, 3D effects and chartjunk that obscure values.
- Truncated axes that exaggerate small changes without clear disclosure.
- Unlabeled percentages or metrics without denominators.
- Combining incompatible grains or time windows.
- Presenting stale or missing data as current zero values.

### Validate
- Can users answer the intended decision question correctly?
- Are values and trends consistent with the underlying dataset?
- Can a screen-reader user obtain equivalent values and context?
- Are freshness, missingness, uncertainty and definitions clear?

## 6. Responsive behavior and adaptive layout

### Use when
Content is consumed across varying viewports, zoom levels, orientations, embedded containers or input modes.

### Pattern
- Let content and task constraints determine breakpoints; do not target device names as the primary layout model.
- Prefer intrinsic sizing, flexible tracks, min/max constraints and content reflow over fixed pixel dimensions.
- Use Grid for two-dimensional relationships and Flexbox for one-dimensional alignment; use container queries when a component must adapt to its own available space.
- Preserve semantic and focus order as layout changes.
- Keep touch targets, controls and critical information usable without hover.
- Test long content, localization, enlarged text, 200%/400% zoom and narrow widths.

### Avoid
- Horizontal scrolling for ordinary prose or core tasks at common viewport widths.
- Fixed-height cards that clip translated or user-generated content.
- Hover-only interactions.
- Breakpoints chosen only to match a list of popular devices.

### Validate
- Content reflow and no loss of functionality at zoom.
- Keyboard/focus order across breakpoints.
- Real-device behavior, touch targets, orientation and embedded-container widths.

## 7. Motion and transitions

### Use when
Motion clarifies continuity, spatial relationships, feedback, progress or a change in state.

### Pattern
- Give each motion effect a functional purpose and a clear start/end state.
- Keep essential information and task completion independent of animation.
- Respect `prefers-reduced-motion`; provide reduced or removed motion where appropriate.
- Avoid large, rapid or persistent movement that competes with reading or causes discomfort.
- Keep focus and reading order stable through transitions; announce meaningful status changes to assistive technology.
- Use motion sparingly and consistently so it teaches rather than distracts.

### Avoid
- Decorative autoplay, parallax or looping movement that adds no information.
- Motion as the only indicator of success, error or selection.
- Animating layout in ways that move focused controls unexpectedly.

### Validate
- Reduced-motion behavior, focus retention and screen-reader status.
- Task completion with animation disabled.
- Performance on lower-powered devices and under reduced frame rate.

## 8. Localization and multilingual content

### Use when
Users differ in language, script, locale, date/number conventions, cultural context or network/device conditions.

### Pattern
- Design layouts for text expansion, different scripts, bidirectional text and variable line breaks from the beginning.
- Keep content externalized and avoid concatenating sentence fragments that cannot be translated naturally.
- Use locale-aware formatting for dates, numbers, currency, addresses and names.
- Preserve meaning and task clarity rather than translating word-for-word.
- Test with fluent speakers and people in the target context; translation review alone is not usability testing.
- Support low-bandwidth, offline and lower-cost device conditions where they are part of the audience's reality.

### Avoid
- Flag icons as the only language selector.
- Fixed-width layouts that clip longer translations.
- Treating one language or cultural convention as the default for every audience.
- AI translation without human review for high-impact or safety-critical content.

### Validate
- Native-speaker review, task success and content comprehension.
- Text expansion, script shaping, font fallback and bidirectional layout.
- Locale formatting, input methods and low-bandwidth behavior.

## 9. Error prevention, feedback and recovery

### Use when
An action can fail, take time, affect user data or have a consequential outcome.

### Pattern
- Prevent predictable errors through constraints, clear affordances, examples and safe defaults.
- Communicate system status at the point where users need it: pending, success, empty, no-results, offline and error are distinct states.
- For destructive or irreversible actions, explain the consequence and target; use confirmation only when it meaningfully reduces risk.
- Prefer undo or a recovery path where feasible.
- Preserve user work across validation errors, network interruptions and retries.
- Make asynchronous operations idempotent or otherwise guard against duplicate submissions.
- Use plain-language messages that explain what happened, what remains safe and what the user can do next.

### Avoid
- Generic error pages with no next action.
- False success messages before the server confirms completion.
- Confirm dialogs for every minor action, which train users to dismiss them.
- Destructive defaults and irreversible actions without clear consequence.
- Treating a timeout as proof that a request did not complete.

### Validate
- Failure injection for timeout, offline, partial response and duplicate action.
- Recovery completion and data-loss rate.
- Error-message comprehension and screen-reader announcement.

## Pattern selection matrix

| Situation | Start with | Primary risk to test |
|---|---|---|
| Users cannot find content | IA, navigation, search | Mislabeling and hidden routes |
| First use feels overwhelming | Progressive onboarding | Forced setup and permission fatigue |
| Form completion fails | Native form patterns and recovery | Lost input and inaccessible errors |
| Metrics do not drive action | Decision-first dashboard | Misleading definitions or stale data |
| Layout breaks across devices | Intrinsic responsive layout | Clipped content and focus-order drift |
| Animation distracts | Purposeful/reduced motion | Essential information hidden in motion |
| Regional users struggle | Localization by context | Translation-only adaptation |
| Operations fail unpredictably | Explicit lifecycle and recovery states | False success and duplicate actions |

## Source traceability and limits

This cross-source synthesis draws on the supplied source notes for *About Face*, *A Web for Everyone*, *The Design of Everyday Things*, *Don't Make Me Think, Revisited*, *Designing User Interfaces*, *CSS: The Definitive Guide*, *Learning React*, *Web Performance in Action*, *Content Design*, *Strategic Writing for UX*, *Observing the User Experience*, *Mapping Experiences*, *Lean UX*, *Inclusive Design for a Digital World*, *Nudge: The Final Edition*, *Designing Data-Intensive Applications*, *Thinking with Type*, *The Elements of Typographic Style*, *HTML & CSS QuickStart Guide*, *Thinking with Types*, *Grid Systems in Graphic Design* and *Making and Breaking the Grid*.

The patterns are original cross-source recommendations, not verbatim book content. Technical details that change—browser behavior, WCAG interpretation, framework APIs, design-tool capabilities, security and legal obligations—must be checked against current official documentation. The notes are not a substitute for participant testing or professional legal/security review.
