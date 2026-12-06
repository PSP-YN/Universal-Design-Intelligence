# End-to-End Product, UI/UX and Interface Design Practice

A practical master guide for web, mobile, desktop, embedded interfaces and developer tools. It complements the Design Intelligence Engine and Product UI/UX Playbook. Use the smallest research and design effort that safely resolves the current uncertainty; this is not a rigid waterfall.

## 1. Evidence before screens

Record the product and context, audience, primary task, user trigger, current workaround, frequency, consequences, project outcome, constraints, evidence source/date/sample/confidence, platform, devices, network, language, accessibility, privacy and safety needs, existing architecture, analytics and support issues.

Frame the problem: When [context], [audience] needs to [job] because [evidence], but [barrier]. Mark unverified clauses as hypotheses. Never invent personas, quotes, market size or needs.

| Question | Method | Common failure |
|---|---|---|
| What do people do? | Contextual inquiry, observation, diary study, support-log review | Asking only what people claim |
| Why does it happen? | Semi-structured interview plus observation | Leading/hypothetical questions |
| Can the task be done? | Usability test with realistic scenarios | Testing preference instead of task success |
| How common is it? | Analytics or survey with defined sample | Treating convenience samples as representative |
| Which concept is clearer? | Comparative prototype task test | Showing concepts without context |
| Did a change help? | Instrumented experiment or controlled comparison | Claiming causality from uncontrolled data |

Recruit by relevant behavior and context. Obtain informed consent, minimize data, protect recordings and set retention/deletion rules. Do not send private research to external tools without permission.

## 2. Product framing and measurement

Define user jobs, task hierarchy, primary/alternate journeys, scope, non-goals, dependencies, risks, reversibility, outcome metrics and guardrails. Every metric needs numerator, denominator, population, time window, event semantics and limitations. Pair conversion/speed with quality, accessibility, error, support and trust guardrails. Define instrumentation before implementation.

## 3. Information architecture and content

Inventory pages, screens, objects, actions and content. Group by user mental model and task sequence, not internal org chart. Define global/local/contextual navigation, taxonomy, naming, search, filters, content model, ownership, lifecycle and localization. Test labels when navigation risk is high.

Every page should answer: where am I, what can I do, what happened, what happens next, and how do I recover? Do not rely on color, icon-only controls or hidden gestures as the sole carrier of meaning. Design content before final layout, including realistic labels, help, empty states, validation and errors.

## 4. Interaction and service design

Map entry, authentication, permissions, interruption, recovery, cancellation, support and exit. For each step document user intent, system responsibility, trigger, preconditions, state transition, data changed, authorization boundary, feedback, latency, retry, undo, input modes, assistive technology and relevant analytics.

Model initial, loading, partial, success, empty, validation error, system error, offline, permission denied, expired session, disabled, pending and cancelled states. Do not collapse distinct states into a spinner or generic toast. Destructive actions need proportionate confirmation, clear consequences and recovery/undo where feasible.

## 5. Wireframes and prototypes

Prototype the riskiest assumption first. Sketch for structure and alternatives; wireframe for hierarchy and flow; clickable prototype for task comprehension; high-fidelity prototype for visual/responsive detail; working slice for real data, permissions, latency and failures. Write tasks that do not reveal the answer. Observe completion, wrong turns, hesitation, recovery and workarounds. Record context and limitations; do not generalize from a tiny sample.

## 6. Visual design and art direction

A direction needs a visual thesis, not adjectives alone. Specify brand character, composition, grid, alignment, density, focal hierarchy, type families/fallbacks/scale/weights/line-height/measure, semantic color roles, shape, spacing, elevation, imagery, iconography, illustration, data visualization, motion purpose, reduced-motion fallback and responsive transformations.

Use distinct concepts when direction is materially uncertain. Compare task clarity, audience fit, accessibility, distinctiveness, feasibility and content density. Avoid defaulting to generic card grids, gradients, glass, giant hero text or decorative motion without product rationale.

### Layout and typography
- Use consistent type and spacing scales with documented exceptions.
- Establish readable line length; do not use size as the only emphasis.
- Check realistic copy, dense tables, empty data, long names and translated strings.
- Avoid fixed heights for content that wraps or scales.
- Prefer intrinsic layout and content-driven breakpoints.
- Verify contrast for text, controls, borders, focus and semantic states.
- Preserve meaning when color is removed or viewed in grayscale.

## 7. Design systems and Figma-to-code

Separate primitive tokens from semantic roles. Use stable names such as text.primary, surface.canvas, action.primary, border.subtle, focus.ring and status.danger. Document themes, contrast, modes, platform mapping and exceptions.

For every component define purpose, anatomy, API, variants, composition, interactive states, responsive behavior, semantic element/role, accessible name, keyboard model, focus, motion, reduced-motion behavior, usage, anti-patterns, examples, owner, version and migration policy.

Figma is not automatically the source of truth. Define token/component mapping to code, drift detection, ownership, approval and breaking-change migration. Combine automated token checks, visual regression and human review.

## 8. Accessibility and inclusive quality

Use WCAG 2.2 AA as a baseline where applicable, plus platform guidance and user needs. Check semantic landmarks, heading order, accessible names, keyboard reachability, focus order/visibility, no traps, dialog/route/async announcements, contrast, zoom/reflow, pointer targets, gesture alternatives, captions/transcripts, audio description, reduced motion, flashing, non-color cues, plain language, localization, RTL and authentication barriers.

Combine automated scans, keyboard-only review, screen-reader testing, zoom/reflow and disabled-motion testing. Record browser, OS, assistive technology and version. Never claim conformance from a screenshot or automated score alone.

## 9. Responsive and frontend implementation

Design for constraints, not device mockups. Test fluid widths, 320 CSS px where relevant, zoom, orientation, touch and keyboard. Preserve reading and focus order as layouts transform.

Inspect the existing repository before changing architecture. Prefer semantic HTML and native controls. Keep state transitions explicit and server authorization authoritative. Validate client and server. Handle latency, retries, cancellation, stale data, offline and partial failure. Optimize images, fonts, JavaScript and rendering based on measurements. Respect security, privacy and data minimization. Do not ship dead controls, fake data or pretend integrations.

## 10. Content, trust and conversion

Write labels as actions or recognizable objects. Errors should explain what happened, what to do and whether data was saved. Explain price, eligibility, permissions, limitations and irreversible consequences before commitment. No false urgency, hidden fees, preselected consent, confirmshaming or fabricated social proof. Align marketing promise with actual product capability.

## 11. QA and release gate

Check primary and alternate tasks, real controls, empty/loading/error/offline/permission/success states, target widths and input modes, keyboard/focus/semantics/contrast/zoom, content/links/localization, production performance, security/privacy/authorization, destructive actions, browser console/network failures and rendered output.

The release report states exact build/commit, commands and outcomes, browser/device/viewport, accessibility methods, performance conditions, defects and untested areas. A numeric score cannot override a critical blocker.

## 12. Prioritization and iteration

Rank findings by severity, reach, task impact, frequency, confidence and cost. Fix data loss, security, access barriers and primary-task failures before polish. Record root cause, acceptance test and regression check. Re-measure after release; implementation is not proof of success.

## 13. Human/AI handoff packet

Provide brief, evidence ledger, task flows, sitemap, content model, visual thesis, tokens, component contracts, screen/state inventory, platform constraints, acceptance criteria, test data and source links. Require inspection of existing code, preservation of working architecture, functional controls, rendered-output testing and an explicit unverified-items report.

## 14. Decision record

For consequential decisions record context, options, evidence, constraints, decision, trade-offs, accessibility/privacy impact, rejected alternatives, validation, owner, date and review trigger.
