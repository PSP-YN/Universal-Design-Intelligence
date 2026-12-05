# Product UI/UX Playbook

Use this playbook for every new or existing website, app, dashboard, SaaS product, developer tool, mobile interface and hackathon project. It is the practical execution layer for `docs/DESIGN-INTELLIGENCE-ENGINE.md`.

## Phase A — Discovery

- Inspect repository, running app, stack, routes, assets, tokens, existing components, tests and git status.
- Identify primary audience, top user task, context of use, device/network constraints, language, accessibility needs and risk.
- Separate confirmed facts from assumptions. Use the Mom Test principle: ask about recent real behavior and workarounds, not hypothetical willingness.
- Build a screen inventory and list critical journeys. Do not start with a dashboard template.
- Search local books for the relevant topic and record source/locator. Verify current technical requirements from official sources.

**Deliverables:** concise brief, evidence/assumption ledger, task flow, scope and measurable acceptance criteria.

## Phase B — UX architecture

- Define information architecture, navigation, page hierarchy, search/filter strategy and content model.
- Map the primary journey, alternate paths, error recovery and edge cases.
- Identify forms, permissions, destructive actions, empty states, onboarding, loading, success, failure, offline and session-expiry states.
- Reduce unnecessary decisions and memory burden. Prefer recognition, visible system status, clear constraints and undo/recovery.
- Define content before final layout: real labels, realistic data, instructions, errors, empty states and confirmation copy.

**Deliverables:** sitemap/route map, flows, wireframes or low-fidelity layout notes, state inventory and content outline.

## Phase C — Visual direction

Create at least two meaningfully different directions when the project has substantial visual identity decisions. Compare them on task clarity, brand fit, accessibility, distinctiveness, feasibility and content density. Select one and document why.

Specify:
- Visual thesis, brand personality and references.
- Typography system and multilingual fallbacks.
- Semantic color palette, light/dark/high-contrast requirements.
- Grid, spacing, sizing, breakpoints and max-widths.
- Surface, border, radius, elevation and icon rules.
- Image/illustration art direction and asset sourcing.
- Motion principles and reduced-motion behavior.

Do not choose visual styling solely because it is trendy or easy for a generator to produce.

## Phase D — System and components

- Establish tokens before repeated component styling.
- Separate primitive values from semantic roles.
- Define component anatomy, variants, states, responsive rules and accessibility contracts.
- Prefer native HTML and platform conventions; add ARIA only to supply missing semantics.
- Avoid one-off values unless a documented exception is necessary.
- Build realistic sample content before judging hierarchy or density.

## Phase E — Implementation

- Preserve the existing stack and architecture unless evidence justifies a change.
- Build the page skeleton and content hierarchy first; then responsive layout; then interaction; then visual refinement.
- Ensure every visible control works. No dead buttons, fake links, fake metrics or pretend integrations.
- Use robust loading, empty, error, success and disabled states.
- Keep focus visible, forms labelled and errors associated with controls.
- Avoid unnecessary client JavaScript, large dependencies and blocking media.
- Verify data/privacy boundaries and never hardcode secrets.

## Phase F — Verification

### UX and visual
- First-use comprehension and primary-task completion.
- Information hierarchy, content clarity and consistency.
- Realistic data, long labels, localization, empty/error/loading states.
- Screenshots at representative viewport sizes and important component states.
- Compare actual output to the chosen visual direction, not a generic aesthetic score.

### Accessibility
- Semantic structure and accessible names.
- Full keyboard path, visible focus, logical focus order and no keyboard trap.
- Screen-reader landmarks, headings, forms, dialogs, status and error announcements.
- Contrast, zoom/reflow, target sizes, captions and reduced motion.
- Automated axe/WCAG checks plus manual assistive-technology review. Automated pass is not certification.

### Responsive and performance
- Test content-driven widths, at least 320 CSS px through desktop where applicable.
- Check overflow, touch targets, sticky/fixed UI and keyboard on mobile.
- Measure production build, LCP, INP, CLS and asset sizes under stated conditions.
- Check image sizing, font loading, layout shifts, hydration and unnecessary JavaScript.

### Functional and security
- Test core paths and edge/error paths.
- Validate forms server-side; enforce authorization on the server.
- Check input validation, secrets, sensitive data, external links and dependency risks.
- Test navigation/history, refresh, persistence and offline behavior where relevant.

## Phase G — Iterate and report

Rank findings by severity, reach, task impact and confidence. Fix blockers and high-impact issues before polishing minor details. Rerun failed checks and relevant regression suites. Report:

- What changed and why.
- Tests actually run and outcomes.
- Browser/device/viewports covered.
- Accessibility checks automated and manual.
- Performance measurements and conditions.
- Known limitations, assumptions and untested areas.
- Next highest-value improvements.

## Minimum acceptance gate

A UI is not ready merely because it renders. The primary task must work; all visible controls must have meaningful behavior; important states must exist; responsive behavior must be checked; keyboard use must be possible; critical accessibility defects must be fixed; and actual output must be reviewed in a browser. Higher-risk products require representative user testing and more rigorous security/privacy validation.
