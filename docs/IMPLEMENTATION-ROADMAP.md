# UDI Knowledge Library Roadmap

**Scope correction:** UDI is a personal knowledge library, not an application or SaaS product. Library research, source synthesis, topic coverage, evidence quality and practical decision guidance take priority. Software components, dashboards, starter applications and integrations are optional reference assets; do not expand them as a default roadmap. All 24 supplied sources now have concise chapter/major-section synthesis drafts (311 entries). Do not claim human-reviewed or exhaustive source coverage until the drafts, source pages and relevant figures have been independently checked.


## Current completion boundary — 2026-12-06

- **Primary library deliverable:** all 24 supplied sources have chapter/major-section synthesis drafts; source identity, local locator inventory, operational principles, topic navigation, cross-source patterns, design playbooks, local retrieval and the vertical intro reel are present.
- **Automated checks:** 77 Python tests passed (6 skipped); 28 semantic-token contrast checks passed; Figma token exports are current; 171 Markdown links checked with zero missing; private PDFs, EPUBs, extracted text and SQLite corpus are not tracked by Git.
- **CI:** GitHub Actions runs [#123](https://github.com/PSP-YN/Universal-Design-Intelligence/actions/runs/47636543432), [#124](https://github.com/PSP-YN/Universal-Design-Intelligence/actions/runs/47636955352) and [#125](https://github.com/PSP-YN/Universal-Design-Intelligence/actions/runs/47637017600) completed successfully across all four jobs: MCP adapter, Next.js starter (including Playwright and rendered-route viewport audit), Remotion starter and React library. Runs #124 and #125 were polled and all four jobs reported success.
- **Not a blocker for the library-first deliverable:** optional app-level authentication, real backend integrations, live data, deployed showcase/domain, virtualization and additional component variants. These remain deferred unless a concrete personal project requires them.
- **Library-specific acceptance still open:** human source-page and figure review, plus exact supplied-file provenance for *The Mom Test* and *Refactoring UI*. These require source-owner review; they do not require a phone, a deployed app or device testing. **Optional software/reference-asset acceptance:** screen-reader and physical-device checks, real participant testing, and a selected Figma-file round-trip apply only when validating those optional interfaces or integrations. **AI benchmark acceptance:** paired trials in real AI tools require actual tool runs and human-reviewed outputs.

## Stage 0 — Knowledge corpus and research (primary)
- [x] Locate 24 source books in the project root (19 PDFs, 5 EPUBs)
- [x] Extract searchable text from all 24 documents
- [x] OCR the scanned Don Norman PDF (261 pages)
- [x] Build a local SQLite FTS5 index (11,288 passages)
- [x] Add initial source register and cross-source synthesis notes
- [x] Preserve EPUB spine sections and navigation headings as searchable locators; retain PDF page indices
- [x] Add a generated EPUB section index for chapter-level retrieval
- [x] Add 34 operational design principles with source locators, application rules, validation checks and an explicit 24-book coverage matrix
- [x] Add a navigable knowledge-library charter, topic index, reusable entry template and editorial quality standard
- [x] Add applied field guides for interaction states, visual hierarchy/layout, information architecture/navigation, form design/validation and design review/quality validation
- [x] Add end-to-end product/UI/UX practice covering research, product framing, IA, interaction, visual direction, systems, accessibility, frontend, QA and release
- [x] Route the applied library field guides into task-specific local design/audit context retrieval with bounded context budgets and regression tests
- [x] Add a reproducible local 24-source corpus integrity audit and chapter/section locator register without publishing private book text
- [x] Add explicit source identity/edition evidence boundaries and owner, assistive-technology and AI-benchmark validation protocols
- [x] Verify title, author and publication year for all 24 books; 22 editions verified from local front matter/EPUB metadata, with two externally cross-checked
- [x] Independently verify Refactoring UI (2019) and The Mom Test (2013) publication metadata against bibliographic/author sources
- [ ] Resolve the exact revision/printing of the supplied Refactoring UI and The Mom Test digital files; their extracted front matter does not identify it, so do not infer an edition
- [x] Complete concise chapter/major-section synthesis drafts for all 24 source files (311 entries); physical-page image verification and human review remain open
- [x] Add source-specific visual craft notes for Refactoring UI, Thinking with Type and Grid Systems in Graphic Design, including targeted chapter-level evidence for Refactoring UI
- [x] Add source-specific research/content notes for Content Design, Strategic Writing for UX, Lean UX, Mapping Experiences and Observing the User Experience
- [x] Add selected accessibility/frontend notes for A Web for Everyone, Inclusive Design for a Digital World, CSS: The Definitive Guide, Web Performance in Action, Learning React and HTML & CSS QuickStart Guide
- [x] Add typography/grid notes for The Elements of Typographic Style and Making and Breaking the Grid
- [x] Add product discovery, ethical choice-architecture and reliability notes for Designing User Interfaces, The Mom Test, Nudge, Designing Data-Intensive Applications and Thinking with Types; maintain the distinction between UI sources and specialist engineering sources
- [x] Cross-check accessibility-related book-derived rules against current WCAG 2.2 primary documentation; record AA/AAA distinctions and testable implementation checks in the research addendum
- [x] Cross-check React 19.3, Next.js 16.5 and Core Web Vitals against current official documentation; record project-version alignment and remaining verification gaps
- [x] Cross-check modern CSS layout, cascade, logical properties and preference media features against current MDN documentation
- [x] Automated functional, responsive, axe and screenshot checks across Chromium, Firefox and WebKit; current CSS cross-check is included
- [ ] Optional starter validation: verify CSS features on physical devices and assistive technologies before treating the software examples as fully validated; this is not a blocker for the Markdown knowledge library.

## Stage 1 — Optional software reference assets (not the library's primary objective)
- [x] Operating model, quality gates and agent contract
- [x] Software frontend, content/growth and video roadmap playbooks
- [x] Framework-neutral design tokens and CSS primitives
- [x] Static HTML and SEO hygiene audit scripts
- [x] Responsive design-system showcase
- [x] Global UDI entry point and Codex/Gemini/Agent Skills integration
- [x] Initial React primitives (Button, TextField, Card, Badge, Container, Stack, Cluster)
- [x] React typecheck, build, SSR smoke test and package dry-run
- [x] Next.js App Router + TypeScript software starter
- [x] Playwright browser test harness with axe-core checks
- [x] Shared React package styles imported directly by Next.js starter and verified in browser
- [x] Component lab route with live keyboard/dialog/table examples
- [x] Desktop/mobile layout, navigation, skip-link, 404 and automated contrast checks in browser tests
- [x] Expand React component set (dialogs, tabs, tables, alerts, loading feedback, native form fields, progress)
- [x] Add action menu and pagination primitives with keyboard/browser coverage
- [x] Add a searchable single-select combobox with keyboard navigation, filtering, loading/empty states and ARIA listbox semantics.
- [x] Add searchable multi-select with removable chips, keyboard selection, selection limits and ARIA multi-select listbox semantics.
- [x] Add native date/time inputs with labels, hints, errors, constraints and SSR/browser coverage
- [x] Add per-column text filters and a resolver contract for server-wide selected rows in bulk actions.
- [ ] Add virtualized rows/columns after profiling realistic large datasets and validating keyboard/screen-reader behavior.
- [x] Add initial Linux Chromium screenshot baselines for enterprise workspace desktop and mobile navigation.
- [x] Add responsive overflow checks from 320px through 1440px and axe scans for dark high-contrast and open mobile navigation states.
- [x] Make narrow-screen data tables readable and keyboard-scrollable, with a visible scroll hint.
- [x] Add per-engine Linux screenshot baselines for the landing page, workspace desktop/mobile and keyboard-open mobile navigation in Chromium, Firefox and WebKit.
- [x] Expand visual baselines to component theme controls in light and dark/high-contrast modes and an open dialog; manual screen-reader/physical-device validation remains open.
- [x] Add a secure integration architecture guide and searchable documentation-portal entry, with Playwright content/search/320px/axe assertions and CI rendered-route audit coverage; provider-specific runnable examples and security tests remain open
- [ ] Add integration examples for forms, auth, data fetching and server actions with security tests
- [x] Define versioned local tarball distribution, SemVer/changelog policy, packed-consumer verification and a release checklist; npm registry publication remains an explicit future decision
- [ ] Optional starter validation: manual keyboard-only, screen-reader and user-task evaluation; not required to use or complete the knowledge library.

## Stage 2 — Optional project templates
- [x] Next.js SaaS/product shell starter and product brief
- [x] Hackathon landing page with problem/solution narrative, demo runbook, architecture, measurable impact and team sections (template content explicitly marked for replacement).
- [x] Enterprise dashboard pattern with responsive shell and clearly labelled sample data (no live backend)
- [x] Documentation portal with searchable guides, static guide routes, metadata, sitemap entries and responsive navigation
- [x] Academic mini-project brief, report outline, validation/ethics, demo runbook, presentation and claim-register templates plus a responsive starter route

## Stage 3 — SEO, AEO, GEO and growth
- [x] Initial evidence-based discoverability playbook
- [x] Initial offline technical SEO hygiene audit script
- [x] Next.js metadata, canonical metadata, robots and sitemap starter routes
- [ ] Deployed crawl/indexing and structured-data validation
- [x] Content quality and source checks with explicit evidence, freshness, source and limitation fields
- [x] Privacy-aware analytics event taxonomy and task-funnel template
- [x] Experiment design and reporting template with predeclared metrics, guardrails and stopping rules
- [x] Search and AI referral measurement guide with attribution caveats

## Stage 4 — Video / reels
- [x] Video production roadmap and brief
- [x] Full editorial-to-delivery video/reel playbook covering narrative, claims, rights, capture, editing, audio, accessibility, export, distribution and measurement
- [x] Reusable reel production pack and visual direction brief
- [x] Script and timecoded storyboard templates
- [x] Configurable caption safe-zone validator with aspect-ratio, bounds, line-length and contrast checks
- [x] FFmpeg vertical, square and landscape export starting points
- [x] Reusable motion graphics and Remotion templates (title, lower-third, quote and metric components; vertical and landscape compositions; exact pinned dependencies)
- [x] Audio, visual, caption, technical export and publishing quality checklist
- [x] Platform-specific publishing checklist with explicit revalidation of changing requirements

## Stage 5 — Optional agent and tool interoperability
- [x] Agent instructions for Codex, Gemini, Cursor and GitHub Copilot project contexts
- [x] Global UDI skill entry points for supported local agent systems
- [ ] JARVIS integration (deferred to protect its existing uncommitted changes)
- [x] Local read-only MCP adapter for source-located search, bounded context packs, topic listing and status resource
- [x] Versioned cross-model benchmark cases, fairness protocol, evidence-backed scorecards, weighted scoring and blocker override CLI
- [ ] Run paired baseline/UDI trials on at least two models; collect human-reviewed results before making comparative claims


### Cross-model design benchmark — implemented foundation
- [x] Add three standardized software design/implementation cases and a shared scoring rubric.
- [x] Generate byte-identical task prompts for baseline and UDI-assisted conditions.
- [x] Generate the private UDI context pack only for assisted runs; store SHA-256 fingerprint and UDI revision.
- [x] Add strict evidence-backed dimension scores, acceptance-test completion, confidence and N/A validation.
- [x] Enforce paired case/model/tool/revision/project/environment/trial metadata before comparison.
- [x] Add paired score deltas and multi-trial median/range aggregation.
- [x] Keep generated runs and context packs gitignored.
- [ ] Execute and human-review paired trials with at least two real AI tools; no comparative performance claim until this is done.


### Navigation primitives — completed

- [x] Breadcrumb navigation with a labelled landmark, ordered list, and current-page semantics.
- [x] Compact pagination with bounded page windows, previous/next controls, and current-page semantics.
- [x] React SSR coverage for both primitives.
- [x] Next.js component lab examples for both patterns.
- [x] Browser interaction tests for breadcrumb semantics and page changes.


### Theme and density foundations — completed

- [x] Semantic token overrides for explicit light/dark and system color preferences.
- [x] High-contrast light/dark overrides and compact spacing density.
- [x] Component-lab controls and browser verification.
- [ ] Validate all component states and all status colors in system-dark and high-contrast modes with visual regression and manual accessibility review.


### Starter theme coverage — implemented

- [x] Apply semantic theme colors to the marketing landing page, navigation, illustration, panels and footer.
- [x] Persist appearance preferences and apply them before first paint.
- [x] Verify system dark mode and persistence across navigation.
- [ ] Manual review with real screen readers and physical devices remains open.


### Dropdown menu — implemented

- [x] Accessible action-menu trigger and menuitem semantics.
- [x] Keyboard focus management, disabled-item skipping, Escape and outside dismissal.
- [x] Component lab example and browser interaction tests.
- [ ] Typeahead, submenu patterns, touch-device review and screen-reader validation remain open.


### DataTable interaction increment

- [x] Native table sorting with aria-sort and ascending/descending toggling.
- [x] Optional client-side search with explicit searchable text accessors.
- [x] Client-side pagination, page-size control, and live result count.
- [x] Loading, error, and empty/no-match states.
- [x] Optional row selection, controlled/uncontrolled selected keys, visible-page select-all, and bulk actions.
- [x] Controlled server-driven filtering, sorting and pagination modes.
- [x] URL-synchronized query, sort, page and page-size state with refresh and browser history restoration.
- [x] Per-column text filters with local filtering and controlled server-owned filtering callbacks.
- [x] Server-wide selected-row resolver hook for controlled key sets across pages.
- [ ] Virtualization remains deferred until real large-dataset requirements and accessibility behavior are validated.
- [x] Automated cross-browser interaction tests in Chromium, Firefox and WebKit.
- [ ] Manual screen-reader validation.


### Advanced form lifecycle — implemented

- [x] Generic typed form values, errors and touched state.
- [x] Synchronous/asynchronous full-form validation and field-level async validation.
- [x] Per-field revision protection against stale async results and rejected-validator recovery.
- [x] Text/select and dedicated checkbox bindings, field setters and reset.
- [x] Submit lifecycle, duplicate-submit protection, pending state and status/error feedback.
- [x] Component-lab example, SSR smoke coverage and Playwright validation/recovery tests.
- [ ] Schema-library adapters, field arrays, multi-step workflows and server-side validation examples.
- [ ] Manual screen-reader and mobile assistive-technology evaluation.


### Form error recovery — implemented

- [x] Form-level error summary with alert semantics and empty-state omission.
- [x] Focus summary on demand after failed validation.
- [x] Link summary entries to invalid controls with focus and scroll behavior.
- [x] Preserve field-level error association; form validation and submission remain application-owned.
- [x] Component-lab example, SSR assertions, and Playwright recovery/success tests.
- [ ] Manual screen-reader evaluation and more complex cross-field/async validation examples.


### Server-driven DataTable — implemented

- [x] Controlled filter query and change callback.
- [x] Controlled sort state and change callback.
- [x] Controlled zero-based page index, page count, total row count and page-size callback.
- [x] Current-page-only rendering without local filter/sort/slice in manual modes.
- [x] Local simulated server example and Playwright behavior coverage.
- [x] Network integration example with backend pagination contract and API parameter/security tests (local static demo API; authentication/database authorization remain out of scope).


### Async query foundation — implemented

- [x] Deterministic query-key hashing for serializable keys.
- [x] In-flight request deduplication and stale-time cache reuse.
- [x] Bounded in-memory cache with configurable cache lifetime.
- [x] Retry count and retry-delay configuration.
- [x] AbortSignal cancellation and protection from late stale responses.
- [x] Query snapshots/subscriptions, React useAsyncQuery hook and refetch.
- [x] Prefix invalidation, synchronous cache updates, removal and clear.
- [x] Add a browser-level hook integration example and verify loading, refetch and query-key changes with a simulated provider.
- [x] Abort in-flight requests when the final useAsyncQuery observer leaves; keep shared requests alive while another observer remains.
- [x] Add observer lifecycle tests for unmount/key-change cancellation and shared subscription behavior.
- [ ] Add request lifecycle tests in a dedicated React renderer and integration test with a live backend.
- [x] Add URL query-state synchronization for search, sort, page and page size with browser history restoration.
- [ ] Add mutation helpers and optional persistence only after use cases are validated.


### Command palette — implemented

- [x] Controlled native modal command palette with focus management.
- [x] Ctrl/⌘+K shortcut with opt-out.
- [x] Search across labels, descriptions and keywords with ranked results.
- [x] Grouped results, disabled actions, empty state and active-descendant semantics.
- [x] Arrow Up/Down, Home/End, Enter and Escape keyboard behavior.
- [x] Component lab example and browser tests for shortcut, selection, disabled action, empty state and backdrop dismissal.
- [ ] Manual screen-reader evaluation and mobile touch review remain open.


### Enterprise AppShell and dashboard — implemented

- [x] Router-agnostic React AppShell with grouped navigation, active route state and composable page slots.
- [x] Persistent desktop sidebar, workspace identity, sticky topbar, footer/profile slot and skip link.
- [x] Native mobile modal navigation with Escape, backdrop dismissal, first-link focus and focus restoration.
- [x] Responsive dashboard composition with KPI cards, sortable project table, activity feed and priorities.
- [x] Static workspace routes for Overview, Projects, Analytics, Team and Settings.
- [x] Mobile overflow, active navigation, focus restoration, route behavior and axe checks.
- [ ] Authentication, authorization, role-aware navigation, notifications, real backend integration and command-palette wiring remain application-level work.
- [x] Automated cross-browser functional, responsive and axe testing in Chromium, Firefox and WebKit.
- [ ] Manual screen-reader and touch testing remains required.


### Visual regression and responsive QA — initial baseline

- [x] Playwright screenshot baseline for the full enterprise workspace at 1440px desktop width.
- [x] Playwright screenshot baseline for the open mobile navigation drawer at 390px.
- [x] Stable screenshot preparation disables motion and caret rendering and waits for document fonts.
- [x] Seven viewport widths (320, 360, 390, 768, 1024, 1280, 1440) checked for document/body horizontal overflow.
- [x] Automated axe scans for dark high-contrast workspace settings and the open mobile navigation dialog.
- [x] Add baselines for light/dark/high-contrast component states and dialog state; form/table state baselines remain future coverage.
- [x] Generate and commit the Ubuntu Chromium baseline artifact; validate strict same-runner comparisons in the pinned Playwright 1.65.2 Noble container.
- [x] Add Firefox/WebKit screenshot baselines for the same representative visual states.
- [ ] Manual visual review at 200%/400% zoom, touch and real-device testing.


### Design quality gates — implemented (initial coverage)

- [x] WCAG contrast audit for 28 semantic text, action, status, badge and focus pairs across light, dark and high-contrast themes.
- [x] Contrast audit runs in GitHub Actions and fails the build when thresholds are not met.
- [x] Playwright screenshot baselines for landing desktop, workspace desktop/mobile and mobile navigation drawer.
- [x] Responsive overflow checks at 320, 360, 390, 768, 1024, 1280 and 1440 CSS pixels.
- [x] Automated axe checks for workspace, high-contrast dark settings and mobile navigation dialog.
- [x] Keyboard-scrollable wide-table region with a visible small-screen scroll hint.
- [x] Add Firefox/WebKit screenshot coverage for representative desktop/mobile states.
- [ ] Add physical-device screenshot matrix and human visual review.
- [ ] Manual screen-reader, zoom/reflow, touch-target and real-user usability testing.


### Searchable combobox — implemented

- [x] Controlled/uncontrolled single selection with option descriptions and disabled options.
- [x] Case-insensitive local filtering, loading and empty states.
- [x] ARIA combobox/listbox/option relationships and active-descendant state.
- [x] Arrow navigation, Home/End, Enter selection and Escape dismissal.
- [x] Component-lab example, SSR smoke assertions and browser keyboard/filter tests.
- [ ] Remote async option loading/debounce and virtualization remain application-level extensions; manual screen-reader and touch validation remain open.


### API-backed server DataTable — implemented (local demo)

- [x] Next.js route handler returns server-filtered, sorted and paginated project records with total count/page metadata.
- [x] Query validation rejects invalid page bounds, non-allowlisted page sizes/sort fields/directions, oversized search strings and unknown parameters.
- [x] Client example uses `useAsyncQuery` with AbortSignal, bounded cache and query-key deduplication; DataTable remains in controlled manual modes.
- [x] Playwright API contract/security-input tests and browser search integration test.
- [ ] Replace static fixture with authenticated database access, tenant scoping, authorization checks, rate limiting and audit logging before production use.


### Searchable multi-select — implemented

- [x] Controlled and uncontrolled array values with removable selected-value chips.
- [x] Local case-insensitive filtering, option descriptions and disabled options.
- [x] Optional maximum selection count with disabled remaining options at the limit.
- [x] ARIA combobox/listbox semantics with `aria-multiselectable`, active-descendant and selected state.
- [x] Arrow navigation, Home/End, Enter toggle, Escape close and Backspace removal.
- [x] Component-lab example, SSR assertions, keyboard interaction tests and axe scan.
- [ ] Remote search/debounce, virtualization and manual assistive-technology validation remain application-level work.


### AI toolchain and public resource directory — implemented

- [x] Document a practical discover/research/structure/design/prototype/build/verify/release workflow.
- [x] Compare AI design and coding tools by task, with verification and cost/privacy caveats.
- [x] Document website/application information architecture, landing-page, trust, interaction-state, discoverability and release elements.
- [x] Curate primary references for W3C/WCAG/ARIA, MDN, web.dev, design systems, Playwright, axe-core, Lighthouse, OWASP and AI tool documentation.
- [x] Add public Next.js `/resources` route, homepage navigation, metadata and sitemap entry.
- [x] Add Playwright route, automated axe and responsive overflow coverage.
- [ ] Publish a live UDI documentation/showcase website and configure its real canonical domain; no production deployment was performed in this phase.
- [ ] Add manual screen-reader, keyboard-only, zoom/reflow and task-based user testing for the resource directory.
- [x] Add a beginner onboarding path and contributor quickstart with a documented local setup and quality-gate workflow.
- [ ] Validate a clean external clone on a second machine/account and confirm all documented setup steps without owner-local assets.


### Personal UI/UX design-intelligence foundation — implemented

- [x] Define the full design-intelligence workflow from research and UX framing through implementation and validation.
- [x] Map all 24 local books to relevant product, UX, visual, accessibility, content, frontend and architecture domains.
- [x] Add task-specific local book retrieval and AI context-pack generation for design, audit, implementation, critique and research.
- [x] Add cross-tool handoff guidance for ChatGPT, Codex, Claude Code, Gemini (browser and Android Studio), Cursor, Copilot, Antigravity, Figma AI/Make, v0 and image-generation tools.
- [x] Add project design brief, UX audit, usability-test and design-system specification templates.
- [x] Add evidence-based weighted UI/UX review rubric with critical-blocker overrides.
- [x] Add project-level agent instruction entry points and a local OpenCode design-workflow pointer.
- [x] Add a gitignored owner design-preferences profile that is automatically included in local AI context packs, with a `--no-profile` privacy switch.
- [x] Validate UDI retrieval routing against representative local books and add built-in Python tests.
- [x] Balance every design/audit context pack across core UX, visual, accessibility, research, content and frontend domains while keeping focused research queries narrow.
- [x] Add EPUB section-level locators and ingestion regression tests; distinguish the similarly named typography and Haskell type-system books.
- [x] Add source-filtered and broad OR search modes for the private corpus.
- [x] Add 34 original operational principles and explicit use boundaries for all 24 sources; exhaustive chapter synthesis remains open.
- [x] Use browser audit findings to fix and regression-test a component-lab overflow and mobile accessible-name defect.
- [x] Verify packed `@udi/react` in an isolated consumer project, including ESM exports, TypeScript declarations and CSS imports.
- [x] Verify title, author and publication year for all 24 books; record the two externally verified sources and unresolved exact editions.
- [x] Ensure all 24 books are represented in the operational principles catalogue and a selected source/domain synthesis; see research/notes/CHAPTER-SYNTHESIS-COVERAGE.md.
- [x] Add selected chapter-level synthesis for Observing the User Experience, Designing User Interfaces, CSS: The Definitive Guide, Learning React and HTML & CSS QuickStart Guide, with source locators and version caveats.
- [x] Draft chapter-by-chapter or major-section syntheses for all 24 supplied books (311 entries); page-image verification and human review remain separate gates.
- [x] Build a screenshot + DOM-aware browser audit with responsive overflow, structural checks, console/page errors and axe integration.
- [x] Extend functional, responsive and automated axe coverage to Chromium, Firefox and WebKit.
- [x] Add per-engine Linux screenshot baselines for the landing page, workspace desktop/mobile and keyboard-open mobile navigation in Chromium, Firefox and WebKit.
- [ ] Expand visual regression to more component states, dark/high-contrast modes and additional responsive breakpoints.
- [x] Export canonical tokens as W3C DTCG 2025.10 sets for Tokens Studio, including core, dark, high-contrast and compact-density sets.
- [x] Add deterministic export checks and read-only Figma import review with source/import hashes and conflict reports.
- [ ] Connect a real Figma file and verify variable/Style round-trip, plugin plan constraints and a reviewed change applied to canonical JSON/CSS.
- [ ] Expand component and interaction patterns based on the user's real project needs rather than an arbitrary exhaustive catalogue.
- [ ] Benchmark identical tasks across the AI tools the owner actually uses and track quality, regressions and cost/privacy trade-offs.
- [ ] Complete manual screen-reader, keyboard, zoom/reflow and task-based user testing.


## External validation gates — not honestly automatable from repository CI alone

- [ ] Test with real screen readers (Orca/NVDA/VoiceOver as applicable), keyboard-only navigation and 200%/400% zoom/reflow.
- [ ] Test on physical mobile devices and representative low-powered hardware.
- [ ] Conduct moderated/unmoderated task-based usability sessions with real target users; record consent, evidence and limitations.
- [ ] Connect an explicitly selected Figma file and validate an actual Tokens Studio/Figma Variables round-trip.
- [ ] Run paired baseline/UDI trials in at least two real AI tools, with identical prompts, project snapshots and human-reviewed scorecards.
- [x] Locate external bibliographic records for Refactoring UI (2019) and The Mom Test (2013, ISBN 9781492180746).
- [ ] Confirm whether the local extracted files match those exact records; their supplied front matter remains unavailable.
- [x] Complete concise chapter/major-section synthesis drafts for all 24 supplied sources; exact-edition, page-image and human-review gates remain open.


## Library-first workstream — primary
- [x] Establish a library-first scope charter and explicit non-application boundary.
- [x] Add a navigable knowledge index linked to existing source synthesis, standards and practical guidance.
- [x] Add a reusable evidence-aware knowledge-entry template.
- [x] Add an applied interaction-state and recovery reference covering pending, success, empty, no-results, offline, error, form recovery, destructive actions and validation scenarios.
- [x] Add an editorial quality standard for source hierarchy, claim classification, research synthesis, examples and validation.
- [x] Draft chapter-level notes for all 24 books with text-layer/TOC locators; remaining image verification and human review are explicitly tracked.
- [ ] Audit every existing note for source attribution, claim type, stale technical guidance, unsupported generalizations and practical validation criteria.
- [x] Add a cross-source applied pattern reference for IA, navigation, onboarding, forms, search, dashboards/data visualization, responsive behavior, motion, localization and error recovery; project-specific patterns still require task evidence.
- [x] Add pattern/anti-pattern guidance with context, trade-offs, accessibility and validation criteria; deeper project-specific comparisons remain demand-led.
- [ ] Expand the official-source register for current browser, framework, design-tool and platform behavior; record checked dates and superseded guidance.
- [ ] Add curated case studies only where the source, context and evidence can be verified.
- [ ] Keep application development, dashboards and new software features out of scope unless explicitly requested as supporting library infrastructure.


## 2026-12-06 follow-up — repository work completed from the full audit

- [x] Add dedicated brand identity and visual identity systems playbook.
- [x] Add static graphic design and visual communication playbook.
- [x] Add presentation and pitch-deck design playbook.
- [x] Add motion design and animation playbook, including reduced-motion requirements.
- [x] Add audio, voice, sound design and rights playbook.
- [x] Add illustration, iconography, image direction and licensing playbook.
- [x] Add platform-aware social publishing and measurement playbook.
- [x] Add a per-entry research review metadata schema that distinguishes draft, text review, figure review and claim review.
- [x] Add a canonical remaining-work register separating owner/local-corpus blockers from repository tasks, optional tracks and out-of-scope work.
- [x] Add a standard-library source-register link audit script.
- [x] Link the new playbooks and validation artifacts from the primary library index.
- [x] Targeted W3C accessibility status review on 2026-12-06; WCAG 2.2 remains the current published WCAG 2 standard and WCAG 3 material remains draft-stage. The research register records the scope of this targeted review.

The canonical acceptance record is [REMAINING-WORK-REGISTER.md](validation/REMAINING-WORK-REGISTER.md). Its CORE-01 through CORE-08 entries are not marked complete because they require the owner's private corpus, actual source-page/figure inspection, or the owner's own acceptance session. The full research corpus must remain local and private. These are genuine evidence/owner gates, not tasks that can be honestly completed by editing public Markdown.

The library baseline does not require a phone, mobile app, backend, authentication, SaaS deployment, JARVIS integration, public launch, Figma live-file round-trip or paired AI benchmarks. Keep those optional or out of scope unless a concrete project calls for them.
