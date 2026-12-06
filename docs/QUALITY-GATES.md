# Quality Gates and Release Checklist

A gate is pass / fail / not applicable / blocked. Include evidence and test date. Never turn “not tested” into “pass”.

## Gate 1 — Product clarity
- [ ] Audience and primary user problem are explicit.
- [ ] Value proposition is understandable without insider knowledge.
- [ ] Primary user task and success state are defined.
- [ ] Content claims are substantiated.
- [ ] Project profile and constraints are recorded.

## Gate 2 — UX and content
- [ ] Navigation and information architecture match user mental models.
- [ ] Primary action is visually and semantically clear.
- [ ] Forms explain required fields, validation and recovery.
- [ ] Loading, empty, success, error, offline and permission states are designed.
- [ ] Content is concise, specific, plain-language and consistent.
- [ ] No fake urgency, fake testimonials or deceptive consent.

## Gate 3 — Visual design
- [ ] Visual direction is intentional and consistent.
- [ ] Typography has clear hierarchy and readable line lengths.
- [ ] Spacing, alignment and density are consistent.
- [ ] Contrast and focus visibility are checked.
- [ ] Icons are recognizable and not used as the only label for critical actions.
- [ ] Imagery supports meaning and has appropriate rights/alt text.
- [ ] Motion has purpose and respects reduced-motion preferences.
- [ ] The design avoids generic decoration that does not support the product.

## Gate 4 — Responsive and cross-browser
- [ ] Narrow mobile, large mobile, tablet and desktop layouts are checked.
- [ ] No unintended horizontal overflow.
- [ ] Touch targets and keyboard interaction are practical.
- [ ] Navigation adapts without hiding critical tasks.
- [ ] Browser support matrix is recorded.
- [ ] Zoom/reflow and text expansion are tested.

## Gate 5 — Accessibility
- [ ] Semantic HTML and accessible names are present.
- [ ] Keyboard-only navigation works.
- [ ] Focus order and focus visibility are logical.
- [ ] Forms expose labels, instructions and errors.
- [ ] Images/media have appropriate alternatives/captions.
- [ ] Color is not the only carrier of meaning.
- [ ] Screen reader spot checks are performed.
- [ ] Automated scans are supplemented with manual checks.
- [ ] For the Next.js starter, run Playwright + axe checks on all key routes and interactive states.
- [ ] WCAG 2.2 AA is the default target unless a documented reason requires otherwise.

## Gate 6 — Functionality and resilience
- [ ] All visible controls do what their labels promise.
- [ ] Main user journey succeeds end-to-end.
- [ ] Browser tests verify navigation, keyboard entry, mobile overflow and critical success/error paths.
- [ ] Validation and error recovery work.
- [ ] For video work, caption layout passes the configurable safe-zone validator and exports are reviewed on a second device.
- [ ] Remotion starter typechecks, lists both compositions and renders a preview frame in CI.
- [ ] Optional UDI MCP adapter passes in-memory protocol tests with the pinned official SDK.
- [ ] Authentication/authorization boundaries are tested where applicable.
- [ ] Network failure, slow loading and duplicate submission are considered.
- [ ] Data persistence and destructive actions behave as specified.

## Gate 7 — Performance
- [ ] Images are correctly sized and modern formats used where supported.
- [ ] Fonts are limited, subsetted where appropriate and loaded intentionally.
- [ ] Unnecessary JavaScript and dependencies are removed.
- [ ] LCP, INP and CLS are measured using lab and/or field data.
- [ ] Core Web Vitals good thresholds: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1 at the 75th percentile.
- [ ] Performance budgets and test conditions are recorded.

## Gate 8 — Discoverability
- [ ] Important pages are crawlable and indexable as intended.
- [ ] Titles, descriptions, canonical URLs and language are correct.
- [ ] Internal links are descriptive and crawlable.
- [ ] Sitemap and robots rules are correct for deployment.
- [ ] Structured data matches visible page content and current policy.
- [ ] Content demonstrates first-hand value, clear authorship and trustworthy sourcing.
- [ ] AEO/GEO work improves clarity and source-worthiness without promising citations or rankings.
- [ ] Run `python3 scripts/udi_seo_audit.py <built-html-directory>` and review all warnings; this is a limited offline hygiene audit, not an indexing test.

## Gate 9 — Security and privacy
- [ ] Secrets are not shipped to the client.
- [ ] Input is validated server-side where trust boundaries require it.
- [ ] Authentication and authorization are enforced server-side.
- [ ] Personal data collection is minimized and disclosed.
- [ ] Consent and analytics follow applicable law and platform policy.
- [ ] Dependencies and supply-chain risks are reviewed.
- [ ] No unsafe HTML injection or insecure URL handling.

## Gate 10 — Release and learning
- [ ] Critical tests pass and evidence is saved.
- [ ] Real screenshots/video of the tested build are captured.
- [ ] Analytics events map to real user actions and are privacy-aware.
- [ ] Feedback and support path exists.
- [ ] Rollback/recovery procedure exists for production.
- [ ] Known limitations and next improvements are documented.
- [ ] Video assets use the script/storyboard, export and publishing checklists where applicable.


## UI/UX evaluation scorecard

For substantial interface reviews, use `docs/design-intelligence/UI-UX-EVALUATION-RUBRIC.md`. Score task success, information architecture, interaction, accessibility, visual craft, responsive behavior, performance, trust and maintainability using evidence. The score is provisional when based only on AI critique or screenshots. Critical task, accessibility, privacy and safety blockers override any aggregate score. Record exact findings and retest acceptance criteria.
