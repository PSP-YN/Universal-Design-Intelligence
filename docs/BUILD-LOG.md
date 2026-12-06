# UDI Build Log

## 2026-12-05 — Next.js software starter and browser quality gate

### Implemented
- Added `templates/software-nextjs/`, a Next.js App Router + React + TypeScript product shell.
- Added responsive page layout, shared UDI package tokens/styles, reusable link/button primitive, product brief, contact placeholder, 404 page and route error boundary.
- Added metadata defaults, canonical metadata, Open Graph/Twitter metadata, `robots.ts` and `sitemap.ts`.
- Added Playwright + axe-core browser test harness and pinned dependency lockfile.
- Added desktop/mobile production screenshots under `showcase/screenshots/nextjs-starter-*`.
- Updated operating skill, quality gates, roadmap, README and root ignore rules.

### Verification performed
- Next.js 16.5.0 production build: passed; home, contact, not-found, robots and sitemap routes prerendered.
- TypeScript: passed.
- ESLint: passed.
- Playwright Chromium: 7/7 passed.
  - Homepage landmarks/title and skip link
  - Primary navigation journey
  - Mobile horizontal overflow
  - Keyboard focus on skip link
  - Homepage axe scan using WCAG 2.0/2.1/2.2 A/AA tags
  - Contact page axe scan using the same tags
  - Not-found route behavior
- React adapter at initial release: build and 8 SSR smoke assertions passed; package dry-run passed.
- Root Python scripts compile; token JSON validates; static HTML audit reports 0 errors; SEO hygiene audit reports 0 errors and one expected missing-canonical warning on the local showcase.
- Production screenshots captured at 1440×1100 and 390×844 and visually inspected.

### Defects found and fixed during verification
- Axe first identified insufficient contrast on small decorative labels; colors were darkened.
- WCAG 2.2 target-size checks then identified small header text links; interactive header targets were expanded to at least 44px high.
- The full browser suite passed after those fixes.

### Limitations
- Automated axe checks do not certify WCAG conformance. Screen-reader, zoom/reflow, manual keyboard review, and task-based user testing remain required.
- No production domain is configured; `NEXT_PUBLIC_SITE_URL` remains an example placeholder.
- No deployment, analytics, conversion experiment or field Core Web Vitals measurement has been performed.
- No changes were made to JARVIS.

## 2026-12-05 — React component expansion

### Implemented
- Added `Alert` with explicit status/alert semantics and four variants.
- Added `Spinner` with an accessible status label and reduced-motion handling.
- Added `Tabs` with roving focus, Left/Right Arrow, Home/End, disabled-tab skipping, and automatic/manual activation modes.
- Added `Dialog` backed by the native modal `<dialog>` element, controlled open state, labelled title/description and Escape cancellation.
- Added generic semantic `DataTable` with caption, scoped column headers, stable row keys, alignment and empty state.
- Added `SelectField`, `TextareaField` and `CheckboxField` with visible labels and hint/error associations.
- Added native `Progress` with determinate/indeterminate modes and accessible labeling.
- Added shared CSS, local package dependency in the Next.js starter and interactive `/components` reference route.
- Added Playwright tests for tab keyboard behavior, dialog open/Escape close, table semantics and axe scans of the component route.

### Verification
- React typecheck and build: passed.
- React SSR smoke: 21 assertions passed.
- Next.js TypeScript and ESLint: passed.
- Playwright Chromium: 13/13 passed.
- Axe WCAG 2.0/2.1/2.2 A/AA tagged scans: 3 routes passed with zero detected violations. A browser assertion verifies that the shared package CSS is actually loaded.
- Optimized Next.js production build: passed; `/`, `/components`, `/contact`, not-found, robots and sitemap routes generated.

### Issues discovered and resolved
- The initial Playwright run reused an old production server on port 3000, which served a stale build. The test harness now refuses to reuse an existing server (`reuseExistingServer: false`); rerun against a fresh dev server passed.
- The tabs keyboard test exposed incorrect Home/End handling when the last tab was disabled. Focus now targets the first/last enabled tab.
- axe identified old/stale header target sizes in the stale server; after fresh-server validation the homepage passed without suppressing the rule.

### Remaining limits
- Dialog has not been manually evaluated with multiple screen readers; native behavior should still be verified in supported browsers.
- Tabs tests cover automatic activation and basic keyboard navigation; manual activation, RTL, dynamic tab removal and focus restoration need further tests.
- DataTable is not a sortable/filterable data grid; those interaction patterns require separate requirements and testing.
- Visual regression, multi-browser, manual keyboard/screen-reader and real-user tests remain pending.


### Visual verification follow-up
- The first component-lab screenshot revealed that the Next.js app still imported an older local CSS snapshot, so several new component styles were not visible despite passing semantic browser tests.
- Fixed the root layout to import `@udi/react/tokens.css` and `@udi/react/styles.css` directly from the local package.
- Added a browser assertion for tab and alert computed styles; all 12 tests passed after the change; subsequent form/progress increment raised the suite to 13 passing tests.
- Re-captured and visually inspected the production component-lab desktop screenshot. Desktop and mobile component-lab screenshots are saved alongside the starter screenshots.


## 2026-12-05 — Form and progress primitives

- Added SelectField, TextareaField, CheckboxField and Progress to `@udi/react`.
- Added form-control examples to `/components`, with label and native input semantics verified in Chromium.
- React SSR smoke checks 21 assertions. React typecheck/build, Next.js TypeScript, ESLint, all 13 Playwright tests and the optimized production build passed.


## Navigation primitive increment

Added Breadcrumbs and Pagination to the React package and component lab. Breadcrumbs uses a labelled navigation landmark and marks the current page. Pagination exposes a compact page range, previous/next controls, and the current page using aria-current. React typecheck/build and 26 SSR assertions passed. Next.js typecheck, ESLint, 15 Playwright Chromium tests, and optimized production build passed.


## Theme and density increment

Added semantic token modes for system/light/dark, high contrast, and compact density. Added consuming-app theme controls to the component lab; the React library itself does not mutate global document state. Verified theme/density interaction in Playwright. React typecheck/build and 26 SSR assertions, Next.js typecheck, ESLint, 16 Playwright Chromium tests, and optimized production build passed.


## Full starter theme coverage

Extended semantic theme tokens across the Next.js landing page, custom dashboard illustration, header/navigation, panels, footer, forms and shared component states. System dark mode is applied automatically. Appearance preferences persist in local storage and a small pre-hydration bootstrap applies them before first paint. Added tests for system-dark surfaces and persistence across navigation. Typecheck, ESLint and all 18 Chromium tests passed.


## Dropdown menu increment

Added DropdownMenu to the React package and component lab. It implements first-enabled-item focus, Arrow Up/Down navigation, Home/End, Escape with trigger restoration, disabled-item skipping, and outside pointer/focus dismissal. Added browser tests for keyboard and outside-click behavior. React typecheck/build and 29 SSR assertions passed; Next.js typecheck, ESLint, and 20 Chromium tests passed.


## DataTable: sorting, search and pagination

Extended the native semantic DataTable with optional sortable columns, accessible sort state, global search, client-side pagination and page-size selection, result counts, and loading/error/empty states. The component lab demonstrates sorting/search and a two-row page. Automated browser checks cover both sort directions, filtering/no-match, page-size changes, and existing table semantics. These are client-side operations over supplied rows; server-side table state and selection/bulk actions remain future work.


## DataTable selection and bulk actions

Added optional row selection with controlled or internal state, visible-page select-all/clear behavior, an indeterminate header checkbox, selected-row count, clear-selection control, and configurable bulk action callbacks. The component lab demonstrates a non-destructive review action. Selection uses native checkboxes and the table remains a semantic HTML table rather than claiming ARIA grid behavior.


## Form error recovery increment

Added FormErrorSummary to the React package. It renders a form-level alert only when errors exist, provides links to corresponding controls, focuses/scrolls the selected control when a link is activated, and can focus its heading when mounted after a failed submission. Added a working local-validation example to the component lab and browser coverage for failed validation, focus movement, error clearing and successful local validation. The component intentionally does not own form state, validation rules or network submission.


## Server-driven DataTable increment

Added opt-in controlled manual modes for filtering, sorting and pagination. The parent supplies the current page, zero-based page index, page count, total matching row count, filter query and sort state. User actions emit callbacks; the component does not locally re-filter, re-sort or slice the server page. Added a component-lab example with a local in-memory query handler and browser coverage for page changes, filtering, sorting and result ranges. Network fetching, debounce, cancellation, race protection and server selection semantics remain application-owned.


Verification after server-driven DataTable work: React typecheck and 32 SSR assertions pass; Next.js typecheck and lint pass; 28 Playwright Chromium tests pass; optimized production build passes. The server-mode browser example covers controlled filtering, sorting, page changes, page-size changes and total-result ranges.


## 2026-12-05 — Async query foundation

Implemented a dependency-free QueryClient and React useAsyncQuery hook in the React adapter. The client supports deterministic serializable query keys, in-flight deduplication, stale-time cache reuse, bounded cache entry count, cache expiry on access, retries with configurable delay, AbortSignal cancellation, late-response suppression, subscriptions, refetch, cache updates, prefix invalidation and removal.

Added a Node test suite for key hashing, deduplication, cache reuse, cache update, invalidation retaining stale data, retries, cancellation/race suppression, bounded eviction and removal. Updated the React package usage guide and roadmap.

The first Next.js browser run correctly exposed a stale local package snapshot; the starter dependency was force-refreshed. Port 3000 was occupied by an unrelated process that could not be terminated with the current user permissions, so the Playwright test server was moved to port 3100 rather than interfering with that process.


### Query hook integration example

Added an async query example to the Next.js component lab using a bounded QueryClient and useAsyncQuery. The local simulated provider demonstrates initial loading, successful data, cached-data retention during refetch and changing query keys. It uses no external service or credentials. Added a Playwright test for the full browser interaction.

Verification: React typecheck/build, 32 SSR assertions, 17 QueryClient assertions and package dry-run passed. Next.js typecheck and ESLint passed; Playwright Chromium passed 29/29; optimized production build passed. The live backend and real network failure integration tests remain open.


### GitHub CI workspace-order correction

The first GitHub Actions run passed the React-library job but failed the Next.js job because the starter consumes the React package through a local file dependency and its compiled dist output is intentionally gitignored. The local developer environment had already built dist, which masked the missing CI prerequisite. Updated the starter CI job to install and build the React package before installing and checking the Next.js starter. This keeps generated build output out of Git while making the workflow reproducible from a clean checkout.


## 2026-12-05 — Command palette component

Added a reusable controlled CommandPalette component to @udi/react. It uses the native modal dialog, supports Ctrl/⌘+K, grouped command search with ranked matching, description/keyword matching, disabled actions, empty results, active-descendant semantics and Arrow/Home/End/Enter/Escape keyboard controls. Added semantic styling, a component-lab demonstration and Playwright browser coverage.

The initial backdrop test clicked the dialog surface rather than the actual backdrop and failed; the test was corrected to click outside the modal at the viewport edge, then passed. This was a test-target issue, not a component behavior defect.


## 2026-12-05 — URL-synchronized table state

Added `useUrlTableState` and pure parse/write helpers to `@udi/react`. The hook synchronizes query, zero-based page index, page size and sort state with configurable URL parameters. It preserves unrelated parameters and URL fragments, validates page sizes and sort keys, supports push/replace history modes, restores state on refresh and responds to browser Back/Forward navigation. It uses the History API directly and remains independent of Next.js routing and backend transport.

Added a component-lab demonstration, Node assertions for malformed values/configurable names/URL preservation, and Playwright checks for initial URL restoration, refresh, query updates and browser history navigation.

Verification: React typecheck/build, 32 SSR assertions, 17 QueryClient assertions and 17 URL-state assertions passed. Next.js typecheck and ESLint passed. Playwright Chromium passed 34/34. This hook does not fetch data, debounce search, enforce authorization or infer total pages; those remain application responsibilities.


## 2026-12-05 — Advanced form lifecycle

Added the generic `useForm<T>` hook to `@udi/react`. It provides values, errors, touched state, typed field setters, text/select and checkbox bindings, full-form and field-level synchronous/asynchronous validation, submit lifecycle, status/error feedback, reset, and duplicate-submit protection. Per-field validation revisions suppress stale asynchronous responses; rejected field validators produce an actionable error rather than an unhandled rejection. The hook is dependency-free and does not prescribe a schema library or transport.

Added a component-lab workspace signup example with required-field validation, a reserved-name async check, stale-result handling, simulated submission and recovery. No data is transmitted. Added SSR smoke coverage and browser tests for invalid submission, async field validation, successful submission and stale response suppression.

Verification: React typecheck/build, 32 SSR assertions, 17 QueryClient assertions, 17 URL-state assertions and 3 form-hook SSR assertions passed. Next.js typecheck and ESLint passed. All 36 Playwright Chromium tests passed, including async stale-result suppression and the new checkbox binding. The optimized production build passed. GitHub Actions passed both React-library and Next.js-starter jobs on commit `5d5f916` (run 47546658757). Manual screen-reader and mobile assistive-technology evaluation remains required.


## 2026-12-05 — Enterprise AppShell and workspace dashboard

Added the reusable router-agnostic `AppShell` component. It provides a persistent desktop sidebar, grouped navigation, active-route matching, workspace identity, sticky topbar, composable action/footer/breadcrumb slots, skip link and a native mobile modal navigation drawer. Mobile navigation supports Escape, backdrop dismissal, first-link focus and native focus restoration. Added semantic responsive styling to the canonical component stylesheet.

Added a dashboard example at `/workspace` with responsive KPI cards, sortable project records, team activity, weekly priorities and clear sample-data disclosure. Added static starter routes for Projects, Analytics, Team and Settings; these are labelled as starter patterns and do not pretend to be connected business systems. Added the workspace route to the sitemap. `DataTable` now declares its client-component boundary so it can be consumed safely inside client dashboard modules.

Verification: React typecheck/build, 32 SSR assertions, 17 QueryClient assertions, 17 URL-state assertions and 3 form-hook SSR assertions passed. Next.js typecheck and ESLint passed. All 40 Playwright Chromium tests passed, including desktop dashboard, section routing, mobile drawer/focus restoration, navigation activation, responsive overflow and axe scan. The optimized production build passed and generated the workspace overview plus four static section routes. Manual screen-reader and cross-browser testing remains required.


## 2026-12-05 — Visual regression and responsive QA baseline

Added Playwright screenshot baselines for the public landing page at 1440×1000, the full enterprise workspace at 1440×1000 and 390×844, and the open mobile navigation drawer at 390×844. Screenshot setup forces light color scheme, reduced motion, disabled transitions/animations, hidden caret and waits for document fonts. The snapshots are versioned under `templates/software-nextjs/tests/visual.spec.ts-snapshots/`; unexpected visual changes fail CI and require intentional snapshot updates/review.

Added layout QA across 320, 360, 390, 768, 1024, 1280 and 1440 CSS-pixel widths. Wide data tables retain readable column widths on mobile, expose a visible horizontal-scroll hint, and can be scrolled with Arrow Left/Right when their labelled region has focus. Added axe scans for the dark high-contrast workspace settings surface and the open mobile navigation dialog. Existing dashboard axe scan remains in the main browser suite.

Local verification: all 7 visual/layout/accessibility tests passed; the full 48-test Chromium suite passed with four workers. React package build and tests, TypeScript, ESLint, package dry-run and optimized Next.js production build passed. The 28-pair contrast audit passed locally. Visual baselines are Linux Chromium-specific; cross-engine baselines and verification on GitHub-hosted Ubuntu are still required. Screenshot diffs are regression signals, not a substitute for human visual inspection or assistive-technology testing.


## 2026-12-05 — Design quality gates and visual regression

Added `scripts/validate_design_tokens.py`, a dependency-free WCAG contrast audit for 28 semantic text/action/status pairs, focus indicators, high-contrast theme pairs and light/dark badge pairs. Thresholds are 4.5:1 for normal text and 3:1 for focus indicators. The audit is now a required GitHub Actions step. Current audited pairs all pass; this does not imply every arbitrary product color combination is accessible.

Added screenshot baselines for the landing page and workspace dashboard across desktop/mobile, including the mobile navigation drawer. Added layout-quality checks at 320, 360, 390, 768, 1024, 1280 and 1440 CSS pixels, axe scans for dark high-contrast settings and the mobile drawer, and keyboard horizontal-scroll verification for wide data tables. The mobile table scroll hint had a cascade-order defect; moved the default hidden rule before the narrow-screen override and verified the hint is visible and the table can be scrolled by keyboard.

Playwright now accepts `PLAYWRIGHT_PORT` and uses an isolated `.next-playwright` output directory to avoid colliding with a separately running local Next.js service. The contrast audit reads badge colors from the actual shared component CSS rather than duplicating those values. Verification: 28 contrast checks, 48 Chromium tests, TypeScript, ESLint, and production build all passed locally. Firefox/WebKit and human assistive-technology testing remain open.


## 2026-12-05 — Normalize screenshot typography across Linux runners

GitHub Actions revealed that the first visual baselines were generated with Fedora's system font fallback while the CI runner used Ubuntu's font fallback. This changed line wrapping and page height, causing three screenshot tests to fail despite 45 other browser tests passing. Standardized the design-token font stack on Noto Sans with Arial fallback and added `fonts-noto-core` to the Ubuntu CI setup. This preserves a neutral, broad-coverage sans-serif while making font selection explicit. Screenshot thresholds remain unchanged until the cross-runner result is measured.


## 2026-12-05 — Platform-specific visual baselines

Noto Sans pinning alone did not make Fedora and Ubuntu Chromium screenshots pixel-identical; line wrapping and page height still differed. Rather than loosening the 1.5% screenshot-diff threshold, Playwright now selects distinct `chromium-fedora` and `chromium-ubuntu` projects based on the CI environment. The workflow supports a manual `update_snapshots` input that regenerates Ubuntu snapshots and uploads them as an artifact for review and commit. Each environment keeps strict same-runner comparisons.

The GitHub browser test job now uses the Playwright 1.65.2 Noble container so the Chromium build and Linux browser dependencies are pinned. Container steps run as root, so package installation uses `apt-get` directly rather than `sudo`.


Ubuntu baseline generation completed through the manual `workflow_dispatch` update path. GitHub Actions regenerated four `chromium-ubuntu` snapshots in the pinned Playwright 1.65.2 Noble container and uploaded `udi-ubuntu-visual-snapshots`; all 48 browser tests passed in update mode. The artifact is now included alongside the Fedora baselines so normal CI can perform strict same-runner comparisons without relaxing pixel thresholds.


## 2026-12-05 — Query observer lifecycle and cancellation

Hardened `QueryClient.subscribe` so an in-flight request is cancelled when its final observer unsubscribes, including component unmount and query-key changes. Shared requests remain active while at least one observer remains. Cancellation increments the request revision before aborting, clears stale controller/promise references, and returns an empty query to idle without allowing late results to publish. `useAsyncQuery` now memoizes the `useSyncExternalStore` subscribe/getSnapshot callbacks by client and query key, preventing unnecessary resubscriptions.

Added assertions for shared observer retention and last-observer cancellation. Verification: React typecheck passed; 32 SSR, 20 QueryClient, 17 URL-state and 3 form-hook assertions passed; package dry-run passed. Full Next.js TypeScript and ESLint checks passed; all 48 Playwright Chromium tests passed, and the optimized production build passed with all workspace routes statically generated. GitHub Actions run 47551075612 passed both React-library and Next.js-starter jobs.


## 2026-12-05 — Searchable combobox primitive

Added `ComboboxField` to the React package and component lab. The field supports controlled/uncontrolled single selection, local case-insensitive filtering, option descriptions, disabled options, loading/empty states, associated hint/error messaging, and ARIA combobox/listbox/option semantics. Keyboard support includes Arrow Up/Down, Home/End, Enter and Escape. Remote fetching, debounce and virtualization remain consumer responsibilities.

Verification: React typecheck/build and package dry-run passed; SSR smoke 34 assertions, QueryClient 20, URL state 17 and form hook 3 passed. Next.js typecheck and ESLint passed; Playwright Chromium 50/50 passed including keyboard filtering/selection, empty results, axe scan and existing visual baselines. Optimized Next.js production build passed and all routes prerendered. GitHub CI publication pending.


## 2026-12-05 — API-backed server DataTable example

Added a Next.js `/api/projects` route with a stable response contract (`data`, `page`, `pageSize`, `totalRowCount`, `pageCount`) and server-owned filtering, sorting and pagination. It validates positive bounded page numbers, supported page sizes, a 100-character search limit, sort field/direction allowlists and unknown query parameters. The component-lab client uses `useAsyncQuery` with AbortSignal and query-key state, then supplies the returned page to DataTable manual modes.

This is an executable local integration example backed by static fixture data, not a production backend. It has no authentication, tenant isolation, database or authorization. Verification: TypeScript and ESLint passed; all 53 Playwright Chromium tests passed, including API parameter validation and end-to-end search. The optimized production build passed and exposed `/api/projects` as a dynamic route while prerendering the static pages. Authentication/database authorization remain intentionally unimplemented for this fixture.


## 2026-12-05 — Searchable multi-select field

Added `MultiSelectField` to the React package and component lab. The field supports controlled/uncontrolled array values, removable selected chips, local case-insensitive filtering, option descriptions, disabled options, optional maximum selection count, hint/error messaging and an ARIA multi-select listbox. Keyboard support includes Arrow Up/Down, Home/End, Enter toggle, Escape and Backspace removal. Remote search, debounce, virtualization and server validation remain consumer responsibilities.

Verification: React typecheck/build passed; SSR smoke 37 assertions, QueryClient 20, URL state 17 and form hook 3 passed. Next.js typecheck and ESLint passed; all 56 Playwright Chromium tests passed with four workers, including multi-select keyboard behavior, max-selection enforcement and axe scan. The optimized Next.js production build passed. Manual screen-reader and touch testing remain open.


## 2026-12-06 — Hackathon project landing page template

Added `/templates/hackathon`, a responsive project presentation template with a problem statement/evidence slot, solution narrative, three-step demo runbook, explicit demo-media placeholder, editable architecture flow, outcome metrics with baseline/target/evidence prompts, team ownership and project links. Added page metadata and sitemap entry. The template explicitly warns against presenting placeholders, simulated behavior or unmeasured targets as real results. Added Playwright coverage for section structure/navigation, automated axe scan and mobile/tablet overflow.

Verification: Next.js TypeScript and ESLint passed; all 59 Playwright Chromium tests passed, including the template structure/navigation test, axe WCAG 2.0/2.1/2.2 A/AA scan and 320/360/390/768px overflow checks. Optimized Next.js production build passed and prerendered `/templates/hackathon` as a static route. Initial axe findings exposed insufficient contrast in the new page; foreground/background tokens were corrected and the focused axe test rerun successfully before the full suite. Canonical metadata and sitemap inclusion are asserted in the browser test.


## 2026-12-06 — AI toolchain, website anatomy and public resource directory

Added `docs/TOOLCHAIN-AND-RESOURCES.md`, a public adoption guide covering a complete discover-to-release workflow, AI tool selection by task (ChatGPT, Codex, Claude Code, Cursor, Gemini CLI, Figma AI/Make, v0 and Penpot), website/application elements, a lean open-source-friendly stack, primary design/accessibility/testing/security references, an agent prompt and contribution guidance. The guide explicitly distinguishes design prototypes from production software and automated accessibility checks from conformance.

Added the Next.js `/resources` route and linked it from the homepage navigation. The page presents the AI tool directory, website anatomy checklist, practical tool stack and categorized official resources. Added metadata, canonical URL, sitemap entry, starter documentation and agent entry-point reference.

Verification: React package build passed; Next.js typecheck and ESLint passed; all 62 Playwright Chromium tests passed. The new route passed automated axe WCAG 2.0/2.1/2.2 A/AA checks, canonical/sitemap assertions and overflow checks at 320, 360, 390, 768, 1024 and 1440px. Optimized production build passed and statically prerendered `/resources`. These automated checks do not replace manual assistive-technology or user testing. The repository has not been deployed as a live public website in this phase.


## 2026-12-06 — Scope correction

An unrelated demo outside the personal design/UI/UX scope was retired. Its route, component, styling, tests, sitemap entry, resource links and guide were removed. Development is focused on design intelligence, research synthesis, visual systems, AI context packs and project-specific UI/UX.



## 2026-12-06 — Personal UI/UX intelligence and AI context engine

Added the canonical design-intelligence engine, product UI/UX playbook, 24-book domain map, AI tool adapters and a reusable agent skill. Added `scripts/udi_design.py` to retrieve task-relevant, source-located excerpts from the private local SQLite index and generate design/audit/implementation/critique/research context packs. Added built-in unittest coverage and Copilot/Claude/Gemini/Cursor instruction links.

Corrected the React package CSS subpath exports to include TypeScript declaration targets. Added an isolated packed-consumer smoke test that installs the actual tarball into a clean temporary project, typechecks component/hook imports and checks CSS assets. The first external consumer test exposed missing CSS type declarations; the package exports were updated and the consumer check passed locally.


Local verification for this phase: UDI Python unit tests passed (4/4); the design-token contrast audit passed all 28 pairs; React package typecheck and component/query/form tests passed (37 SSR, 20 QueryClient, 17 URL-state and 3 form-hook assertions); packed standalone consumer installation, TypeScript imports, ESM exports and CSS asset checks passed. The Next.js starter passed typecheck, ESLint, Playwright Chromium 62/62 and optimized production build after removing the unrelated route. The GitHub workflow was updated to run the new Python and packed-consumer checks; that new workflow revision has not yet run on GitHub.


### Browser audit and defect-driven repairs — completed

Added `scripts/udi_browser_audit.mjs` and the `pnpm udi:audit` entry in the Next.js starter. It uses the target project's Playwright/axe dependencies, explicit browser contexts, real route screenshots, DOM/landmark/control checks, responsive document overflow, page/console/network errors and WCAG 2.0/2.1/2.2 axe tags. The audit is explicit about limitations and does not claim user testing or conformance.

The first audit caught a component-lab page overflow caused by a wide table and a serious label-in-name issue in the mobile AppShell menu button. Added layout containment without removing the table's own scroll behavior, corrected the menu accessible name, and added regression tests. Full local audit of five routes at 320, 390, 768 and 1440 CSS px produced 20 screenshots with zero horizontal overflow, zero structural findings, zero axe violations and zero page errors.

Final local starter verification after these repairs: TypeScript passed, ESLint passed, Playwright passed 64/64 and optimized production build passed. CI now runs the same browser audit against the production server after build; this workflow revision has not yet run on GitHub.

Production-mode browser audit (not development mode) passed all 20 combinations: five routes × four viewport sizes. Zero axe violations, structural findings, horizontal overflow, page errors, failed requests or unresolved aborted requests. The GitHub quality workflow now performs the same production-server audit after its build step.


The design-context generator now also includes a gitignored owner-specific design profile when present, so AI tools receive the user’s durable design preferences and project constraints. `--no-profile` omits it for sessions where the owner does not want that context shared. Verified both inclusion and omission locally.

## 2026-12-06 — Private corpus locators and operational design synthesis

- Corrected EPUB ingestion to preserve each spine document as a distinct section with navigation/body-heading locators; the previous flattened EPUB locator `1` is no longer used.
- Rebuilt the local private SQLite index: 24 sources, 2,445,549 extracted words and 11,288 searchable passages. PDF page indices remain intact; EPUB section locators identify chapter/section headings and spine files.
- Added `scripts/build_epub_section_index.py`; its detailed book filenames and section inventory are written under gitignored `local/EPUB-SECTION-INDEX.md`, not published.
- Added source-aware and broad OR search (`--source`, `--any`) to `scripts/search_knowledge.py`.
- Added `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md` with 34 original, actionable design rules, source locators, application guidance, validation checks, explicit scope boundaries and a 24-book coverage matrix.
- Updated design/audit/implementation context packs to include the operational rule catalogue and a balanced core of interaction, visual design, accessibility, research, content and frontend evidence. Focused research remains domain-specific; Haskell type-system material is not misclassified as typography.
- Added EPUB extraction, locator, search-query and source-filter regression tests.
- Validation: Python suite 11/11; design-token contrast audit 28/28; React SSR/query/URL-state/form checks 77 assertions; standalone packed consumer ESM/TypeScript/CSS checks passed; Next.js typecheck and ESLint passed; Playwright Chromium 64/64; optimized Next.js production build passed.
- Still open: exhaustive chapter-by-chapter synthesis and edition verification, manual assistive-technology/user testing, Firefox/WebKit coverage, Figma token synchronization and cross-model output benchmarking.


## 2026-12-06 — Cross-model benchmark and deeper research notes

- Added three reproducible software benchmark cases: SaaS dashboard, product landing page and mobile-first workflow.
- Added a fairness protocol covering paired baseline/UDI trials, identical conditions, evidence capture and limits on claims.
- Added `scripts/udi_benchmark.py` to create runs, validate evidence-backed 0–4 scores, renormalize N/A dimensions, calculate weighted scores, enforce critical-blocker overrides and compare runs from the same case.
- Added seven unit tests for scoring, N/A handling, missing evidence, invalid scores, dimension mismatch, blocker overrides and repeat-trial metadata.
- Added source-specific visual craft, research/content, accessibility/frontend, type/grid, product-discovery, ethics and reliability notes across 21 books (with the existing interaction synthesis covering the other three), with PDF/EPUB locators and explicit coverage caveats.
- Generated benchmark runs are gitignored because future runs may contain private project artifacts.
- No model comparison result is claimed: scorecards remain templates until equivalent runs are performed and human-reviewed.


## 2026-12-06 — Benchmark validation hardening

- Prevented scoring while any acceptance test remains `not-run`; every acceptance test now requires pass/fail/not-applicable, evidence and a reason for not-applicable.
- Added confidence validation and stricter critical-blocker descriptions.
- Restricted comparisons to a single paired baseline/UDI run with the same model/version, benchmark case and trial number.
- Comparison now recalculates both scores from source scorecards instead of trusting stale embedded results and reports the paired score delta.
- Added tests for unrun acceptance tests, missing acceptance evidence, N/A reasons, unpaired conditions, trial mismatch and stale-score recalculation.

- Added paired multi-trial aggregation with strict matching of trial numbers, case, model/version and baseline/UDI condition; reports medians, ranges and paired-delta distribution.
- Added aggregation tests for correct summaries and mismatched trial rejection.

- UDI-assisted benchmark run creation now invokes the local context generator, stores the exact context pack beside the brief, records the UDI Git revision and SHA-256 fingerprint, and adds an attachment instruction. Baseline runs deliberately omit the pack; a missing local evidence index aborts assisted-run creation.
- Added `--no-profile`, `--platform`, `--project` and `--context-limit` options for reproducible context generation and privacy control.
- Scorecard validation now requires tool/model-version, UDI revision and OS/browser/viewport/time-budget metadata; paired and aggregated comparisons reject environment or revision mismatches.


## 2026-12-06 — Interaction design source deepening

- Added selected passage-level notes for The Design of Everyday Things, Don't Make Me Think, Revisited and About Face.
- Expanded evidence around affordances/signifiers, slips versus mistakes, error prevention/recovery, scanning/satisficing, lightweight mobile usability testing, goal-directed scenarios, modeless feedback, progress cues and undo.
- Corrected legacy EPUB locator wording in the initial interaction synthesis to reflect section-title/spine-path locators.


## 2026-12-06 — Source metadata verification

- Verified bibliographic metadata directly from PDF title/copyright pages and EPUB package/title/copyright metadata for 22 of the 24 sources: A Web for Everyone; Don’t Make Me Think; Designing User Interfaces; CSS: The Definitive Guide; Learning React; Web Performance in Action; Content Design; Observing the User Experience; Mapping Experiences; Making and Breaking the Grid; Lean UX; HTML & CSS QuickStart Guide; About Face; Nudge; Grid Systems in Graphic Design; Thinking with Type; The Elements of Typographic Style; Strategic Writing for UX; Thinking with Types; The Design of Everyday Things; Designing Data-Intensive Applications; Inclusive Design for a Digital World.
- Corrected Content Design attribution to Sarah Richards (Kristina Halvorson contributes a foreword, not co-authorship).
- Confirmed Mapping Experiences is the third edition (July 2026), not an unspecified edition; confirmed other available edition statements and ISBNs.
- Explicitly marked Refactoring UI and The Mom Test as having incomplete publication/edition metadata in the supplied extracted files rather than guessing; 22/24 source metadata records are now verified.
- Benchmark run generation now creates a byte-identical `MODEL-PROMPT.md` across baseline and UDI-assisted conditions; `BRIEF.md` carries only run-specific attachment/evidence instructions. Added regression coverage proving prompt equality.


## 2026-12-06 — GitHub Actions runtime and supply-chain maintenance

- Replaced Node 20-targeting checkout/setup-node/pnpm actions with Node 24-compatible releases: actions/checkout v7.0.1, actions/setup-node v7.1.0 and pnpm/action-setup v6.1.1.
- Pinned all three actions to immutable full commit SHAs and disabled persisted checkout credentials because CI only needs read access.
- Set the workflow's installed Node.js runtime to 24. GitHub announced Node 20 runner removal for September 23, 2026; this removes the warning from the affected actions once the updated workflow completes.
- YAML parsed successfully with PyYAML; local Python suite (31 tests), 28-pair contrast audit and `git diff --check` passed.
- Hardened benchmark scorecards to reject missing/edited case acceptance tests and invalid trial numbers; the complete test list must match the versioned case exactly.


## 2026-12-06 — Accessibility, content, grid and performance research addendum

- Added a source-located research addendum covering Inclusive Design for a Digital World, A Web for Everyone, Content Design, Strategic Writing for UX, About Face, Thinking with Type, Grid Systems in Graphic Design, Making and Breaking the Grid, Web Performance in Action, The Mom Test and Lean UX.
- Cross-checked accessibility guidance against the current W3C WCAG 2.2 Recommendation and WAI understanding documents.
- Explicitly separated WCAG 2.2 AA requirements (focus not obscured minimum, dragging alternatives, target size minimum) from the AAA focus-appearance criterion; the notes do not misstate AAA as AA.
- Added practical validation methods for keyboard focus, drag alternatives, target dimensions, content hierarchy, typography, responsive grids, perceived performance and customer discovery.
- Updated source-register and roadmap status only for the accessibility standards cross-check actually completed. CSS, React and current performance-metric cross-checks remain open.
- No private source text, extracted corpus, SQLite index or local profile was added to the repository.


## 2026-12-06 — Refactoring UI chapter-level visual craft synthesis

- Added targeted page-located evidence from Refactoring UI covering feature-first composition, visual hierarchy, spacing systems, responsive layout, typography, color, semantic status communication and surface consistency.
- Recorded source limitations: extracted front matter does not establish publication/edition metadata; PDF locators are extracted page indices; the note is a selected synthesis, not a full-book review.
- Translated the source into practical design and validation checks while keeping visual heuristics distinct from WCAG requirements.


## 2026-12-06 — Current React, Next.js and Core Web Vitals cross-check

- Verified the actual starter dependency versions: Next.js 16.5.0 and React/React DOM 19.3.1; no dependency changes were made.
- Cross-checked selected Learning React and Web Performance in Action guidance against current official React 19.3, Next.js App Router/production, and web.dev Core Web Vitals documentation.
- Recorded React render purity, Effects as external-system synchronization, server/client component boundaries, metadata APIs, production CSS validation, accessible forms, server-action authorization and p75 field-metric thresholds.
- Confirmed the starter uses the Next.js core-web-vitals ESLint config and direct ESLint CLI, consistent with Next.js 16 guidance.
- Kept modern CSS feature compatibility as an open item pending CSSWG/MDN and real-browser verification.


## 2026-12-06 — Research-note integration into AI context packs

- Closed a context-delivery gap: task context packs now include up to three topic-selected, committed research synthesis notes within a 20,000-character budget, alongside relevant private-book excerpts.
- Added task routing for interaction, visual craft, accessibility, content, research/journey and current React/Next.js/performance guidance.
- WCAG-specific tasks select the WCAG 2.2 addendum; React/Next.js/performance tasks select the current framework standards cross-check.
- Added an explicit truncation marker when a note exceeds the context budget; full source notes remain available in the repository.
- Updated README, design-engine documentation and the UDI skill so other AI tools know these notes are injected and when to inspect the full source.
- Added tests for note selection, topic routing, context budget, truncation disclosure and focused research behavior.

## 2026-12-06 — Benchmark context integrity for research-note delivery

- UDI-assisted benchmark creation now rejects context packs that contain private-book excerpts but omit the task-specific research-synthesis section.
- Failed context preparation now removes the incomplete run directory instead of leaving a partial benchmark artifact.
- Updated benchmark tests for note-section enforcement and failure cleanup.
- Real local smoke run for the SaaS dashboard case confirmed selected synthesis notes, private-book evidence, matching SHA-256 scorecard fingerprint, `--no-profile` behavior and Git ignore coverage; the temporary trial-99 artifact was removed after verification.
- Python suite passed 41/41 after the changes.


## 2026-12-06 — Current CSS specification and accessibility cross-check

- Added current MDN cross-checks for Grid subgrid, container queries, logical properties, cascade layers, native CSS nesting, feature queries, reduced motion, color preferences and forced-colors behavior.
- Recorded progressive-enhancement and real-browser validation guidance; did not infer full support for every advanced query type from basic container-query support.
- Updated task routing so CSS/container-query/subgrid tasks receive the current CSS note, and updated source register and roadmap.
- Modern CSS compatibility remains subject to Firefox/WebKit and target-device verification.


## 2026-12-06 — Native date/time field primitive

- Added DateTimeField to the React package with native date, time, datetime-local, month and week input types.
- Preserved the existing field contract: generated/explicit IDs, visible labels, merged descriptions, hint/error association, disabled state, native min/max/step constraints and caller-provided input attributes.
- Added date, time and local datetime examples to the component lab, SSR smoke assertions and browser tests.
- Documented that timezone conversion, validation and persistence remain the consuming application's responsibility.


## 2026-12-06 — External bibliographic cross-check for remaining two books

- Refactoring UI: Google Books records Adam Wathan and Steve Schoger, 2019; the authors' official page confirms the book authorship and product. The supplied 218-page PDF lacks a usable title/copyright page, so the exact revision remains unverified.
- The Mom Test: Google Books records Rob Fitzpatrick, Robfitz Ltd, 2013, ISBN 9781492180746. The supplied 122-page PDF's Calibre metadata shows a May 2017 conversion, not an edition statement; exact supplied edition/printing remains unverified.
- Updated the source register and roadmap: title/author/publication-year coverage is now independently verified for all 24 books; exact edition metadata remains unresolved for these two files rather than guessed.

## 2026-12-06 — Cross-browser quality gate and visual baseline refresh

- Expanded Playwright projects from Chromium-only to Chromium, Firefox and WebKit. Firefox/WebKit run the functional, responsive and axe suites; screenshot baselines remain pinned to Chromium until separate per-engine review baselines are intentionally introduced.
- Firefox native run passed 60 tests with one Chromium-only screenshot test skipped.
- WebKit was executed in the same Playwright 1.65.2 Noble container used by CI because the Fedora 45 host does not provide the older Ubuntu WebKit runtime libraries expected by the downloaded browser bundle.
- Full CI-equivalent three-engine run passed 187 tests with two intentional Chromium-only screenshot skips.
- Cross-browser testing exposed a Firefox dialog test that crashed when reading the native dialog's JS open property through the assertion helper. The test now asserts the reflected open attribute and still verifies Escape dismissal.
- WebKit exposed a client-hydration race in controlled DataTable input tests. Those two tests now wait for App Router network idle before dispatching controlled input/checkbox interactions.
- Reviewed the landing-page and mobile workspace screenshot differences. The landing navigation now includes the Resources route and its hero text width has changed; the mobile workspace baseline has minor stable rendering changes. Updated only those two Chromium snapshots after visual inspection.
- DateTimeField was added to the React package and component lab in this increment; SSR, package-consumer and browser tests cover native date, time and local datetime behavior.


## 2026-12-06 — Cross-browser visual baselines and CI runtime alignment

- Added Firefox and WebKit screenshot baselines for the same representative states already covered in Chromium: public landing page, workspace desktop, workspace mobile and keyboard-open mobile navigation.
- The keyboard-open navigation screenshot now opens the menu with Enter and asserts that the current Overview link receives focus; each browser keeps its own native focus rendering in its baseline.
- Re-generated all Chromium/Firefox/WebKit baselines in the Playwright 1.65.2 Noble image after installing the same fonts-noto-core package used by GitHub Actions. This fixed the initial text-wrap/hero-layout baseline mismatch caused by different system font availability.
- Added HOME=/root to the Playwright step in GitHub Actions. The Playwright container runs as root, while its inherited /github/home path is owned by pwuser; Firefox refuses to launch with that mismatched HOME.
- Extended network-idle hydration waits to form-interaction tests after WebKit exposed a controlled-form submission race.
- CI-equivalent full suite (Playwright 1.65.2 Noble + fonts-noto-core + HOME=/root): 195/195 passed across Chromium, Firefox and WebKit, with all visual snapshots enabled and no skips.
- GitHub run 47570896839 exposed the root-HOME and font-baseline mismatches; the workflow fixes and CI-matched snapshots are included in the next commit and require a fresh hosted run for final confirmation.


## 2026-12-06 — Figma/Tokens Studio token export and safe review

- Added scripts/figma_tokens.py to generate five DTCG 2025.10 token sets from the internal canonical token source: core, dark, high-contrast light/dark and compact density.
- Exported 89 tokens with typed W3C values: sRGB color objects, dimension/duration value objects, font-family arrays, numeric line heights and cubic Bézier arrays. CSS clamp() and unsupported dimension units remain strings rather than being mislabeled.
- Added a manifest with canonical-source SHA-256, per-set counts and per-file hashes; committed deterministic exports under packages/tokens/figma-export/.
- Added a read-only import reviewer for DTCG and Tokens Studio legacy JSON. It reports changed, added, missing and type-mismatched tokens and never mutates canonical JSON/CSS.
- Added nine unit tests for DTCG 2025.10 value-shape validation, deterministic exports, stale export detection, legacy aliases, identical imports and conflict reporting.
- Added docs/FIGMA-TOKEN-WORKFLOW.md and linked it from README/AI tool adapters. The workflow describes Tokens Studio import, theme/mode mapping and review steps.
- Added the export freshness check to GitHub Actions. Live Figma-file synchronization and a real variable round-trip remain open until an actual design file is explicitly connected and reviewed.

## 2026-12-06 — Three-engine and token-export verification

- Final local CI-equivalent Playwright run passed 195/195 tests across Chromium, Firefox and WebKit with all four representative screenshot states enabled for each engine.
- The run used the pinned Playwright 1.65.2 Noble image, fonts-noto-core and HOME=/root to match the GitHub Actions browser environment.
- Python suite passed 51/51 tests; design-token contrast audit passed 28/28 pairs; all five DTCG exports and their manifest passed freshness/shape checks; workflow YAML parsed successfully.
- GitHub Actions run 47571854324 passed both jobs after the Firefox HOME and font-baseline fixes. It includes the expanded Chromium/Firefox/WebKit screenshot baselines and predates only the new Figma token exporter/check; the next push triggers hosted validation of that addition.


## 2026-12-06 — Additional source-located chapter synthesis

- Added USER-RESEARCH-METHODS-CHAPTER-NOTES.md for selected field observation, contextual inquiry, iterative usability testing, mobile research and research reporting evidence from Observing the User Experience (second edition, 2012).
- Added INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md for contextual pattern-library governance and prototype-state design from Designing User Interfaces (2021).
- Added FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md for CSS layout/cascade, React effects/cleanup and semantic HTML/forms from CSS: The Definitive Guide (2023), Learning React (2020) and HTML & CSS QuickStart Guide (2021).
- Preserved PDF extracted-page and EPUB section locators; clearly marked older React/HTML/CSS material as fundamentals and deferred current APIs/support to current official documentation.
- Updated source register, book-to-domain map, skill guidance, roadmap and task routing so relevant notes reach generated AI context packs.
- Added routing tests for user research, interface patterns/prototyping, HTML forms and React/frontend foundations. Full 24-book chapter synthesis remains open.


## 2026-12-06 — Research-note routing priority correction

- The first hosted run for the expanded source notes found that generic SaaS dashboard tasks filled the three-note budget with visual, frontend and discovery notes before receiving the interaction note.
- Reordered routing so explicitly relevant technical/research topics are selected first, while generic design tasks retain interaction, visual and accessibility coverage.
- The test exposed the issue; the priority correction preserves the new source-specific notes without displacing the existing balanced design context.

## 2026-12-06 — 24-book source coverage index

- Added CHAPTER-SYNTHESIS-COVERAGE.md mapping all 24 books to their selected source-specific notes and evidence scope.
- Clarified that every source is represented in the operational catalogue and selected domain synthesis, but the notes are not exhaustive chapter-by-chapter summaries.
- Linked the coverage index from the book-to-domain map and UDI skill; retained the open roadmap item for deeper source-specific synthesis.


## 2026-12-06 — External bibliographic metadata cross-check

- Located a Google Books bibliographic record for Refactoring UI listing Adam Wathan and Steve Schoger, publisher Adam Wathan & Steve Schoger, 2019; the record does not state an edition number.
- Located a Google Books record for The Mom Test listing Rob Fitzpatrick, Robfitz Ltd, October 9, 2013, 136 pages and ISBN 9781492180746; the record labels the issue illustrated/reprint/revised.
- Updated the source register and coverage index with these external facts. Did not claim that either record definitively identifies the supplied local file; local-file matching remains open because the extracted front matter is missing.


## 2026-12-06 — DataTable column filters and cross-page selection contract

- Added opt-in per-column text filters using each column's `searchValue` or `sortValue` accessor. Local mode filters supplied rows; controlled mode emits a complete filter map for server-owned filtering.
- Added `getSelectedRows(keys)` so applications with server pagination can resolve selected records across pages before invoking bulk actions. The parent remains the source of truth for selected keys and data access.
- Added a component-lab example, a browser test for matching/no-match/clear behavior, and shared responsive filter-control styling.
- Kept filter controls outside the native table so they do not introduce non-data header rows or distort table semantics.
- Virtualization remains deferred pending realistic large-data performance requirements and accessibility validation.


## 2026-12-06 — Documentation portal and contributor onboarding

- Added a searchable documentation index and six statically generated guides covering setup, design workflow, research, React components, DTCG/Figma tokens and quality/AI benchmarks.
- Added guide side navigation, table of contents, previous/next navigation, canonical metadata and sitemap entries.
- Added automated search, route, accessibility and 320px responsive-overflow checks.
- Added CONTRIBUTING.md with local setup, private-data boundaries, quality commands and pull-request expectations.
- A clean external clone on a separate machine/account remains an open validation gate.


## 2026-12-06 — Growth measurement and video-production toolkit

- Added an event taxonomy, task-funnel measurement guide, privacy guardrails and an experiment brief template.
- Added search/AI referral measurement guidance that distinguishes known referrals from unknown attribution and avoids ranking/citation guarantees.
- Added an SEO/AEO/GEO content-quality playbook and documented the scope of the existing offline HTML/JSON-LD hygiene audit.
- Added a timecoded video script/storyboard template, quality/publishing checklist and FFmpeg starting presets for vertical, square and landscape exports.
- Added configurable conservative caption safe-zone presets and a dependency-free validator for aspect ratio, normalized caption bounds, line count/length and WCAG text contrast. These presets are explicitly not official platform UI specifications.
- Added a valid vertical-layout example and seven Python regression tests for the validator.
- Added five tests for the offline SEO/JSON-LD audit, excluded Next.js's non-indexable global error fallback, and audited 21 built HTML pages with zero errors. The hackathon page title and two short descriptions were refined after the audit.


## 2026-12-06 — Remotion motion-graphics starter

- Added a separate, isolated Remotion starter pinned to 4.0.548 with React 19.3.1; the UDI Next.js starter dependencies are not changed.
- Added reusable animated title, speaker lower-third, metric reveal and quote-card components with shared motion/brand tokens.
- Added 1080×1920 vertical and 1920×1080 landscape showcase compositions and Studio/render commands.
- Documented sample-content replacement, evidence requirements for metrics, accessibility review and the current Remotion Free License eligibility boundary. UDI does not bundle or sublicense Remotion.


## 2026-12-06 — Local MCP knowledge adapter

- Added an optional, read-only stdio MCP server using the official Python SDK 2.3.0 (MIT), isolated from UDI's base dependencies.
- Exposed source-located private-corpus search, bounded UDI context-pack generation, topic listing and a privacy-safe status resource.
- Owner profile content is excluded by default and only included when explicitly requested. The adapter has no write, arbitrary filesystem, shell or network tools.
- Added in-memory MCP client tests and a host configuration guide.


## 2026-12-06 — Academic mini-project starter

- Added framework-neutral project brief, report outline, validation/ethics checklist, demo runbook, presentation outline and claim/source register.
- Added a responsive `/templates/academic` route with clear navigation, deliverables, workflow and academic-integrity boundaries.
- Added sitemap coverage and a cross-browser route test for key sections and 320–1440px layout behavior.


## 2026-12-06 — Component visual regression expansion

- Added per-engine screenshot assertions for component theme controls in light and dark/high-contrast modes and an open native dialog.
- Expanded the Playwright suite to 72 tests per engine (216 total across Chromium, Firefox and WebKit).
- Updated roadmap and user-facing test coverage counts; generated three per-engine screenshot baselines for each of the new component states. Human visual and assistive-technology review remains open.


## 2026-12-06 — Stable local React package distribution

- Documented the local tarball distribution contract, React peer dependency, ESM/types/CSS export guarantees and package-content boundary.
- Added a 0.1.0 changelog and SemVer/release checklist with packed-consumer verification.
- Marked the local distribution model complete; npm registry publication remains intentionally separate and requires an explicit registry/credential decision.


## 2026-12-06 — Secure application integration guidance

- Added a production-boundary guide for server-verified identity, deny-by-default authorization, tenant-scoped queries, Server Actions/Route Handlers, input validation, cache isolation, abuse controls and privacy-minimized observability.
- Added a security test matrix covering authentication, cross-tenant access, authorization, validation, caching, abuse controls, safe errors, idempotency and uploads.
- Added a searchable documentation-portal guide and linked the security contract from the repository README.
- Kept provider-specific runnable integrations and security tests open; the static projects API remains a local fixture and was not represented as production-ready.

- Added Playwright coverage for the secure-integration guide's portal search, core authorization/tenant-isolation content, narrow-screen layout and automated axe checks; included the documentation index and security guide in the production rendered-route audit.
- The new assertions are committed but await a hosted CI run on the updated commits; the prior green workflow run predates these documentation/test changes.
