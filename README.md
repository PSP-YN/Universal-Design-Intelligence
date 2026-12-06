# Universal Design Intelligence (UDI)

**Universal Creative Engineering System** — a reusable knowledge base, design system, implementation toolkit, quality framework and AI-agent operating protocol.

## Vision
Help humans and AI agents create and improve software, websites, apps, documents, presentations, graphics, video, reels and other digital experiences. Software/frontend is the first specialization. Video and short-form content are second. Other content disciplines follow.

UDI does not guarantee “best design”, search rankings, virality, sales or correctness. It makes decisions explicit, uses evidence, defines measurable quality gates and iterates against real user outcomes.

## Current source corpus
The project contains 24 source books (19 PDFs and 5 EPUBs). Searchable text has been extracted locally, including OCR for the scanned Don Norman PDF. The corpus contains 2,445,549 extracted words and 11,288 searchable passages in a local SQLite FTS5 database. PDF page indices are retained; EPUB sources now preserve section-level locators. All 24 sources are mapped to selected source/domain synthesis and operational principles; see research/notes/CHAPTER-SYNTHESIS-COVERAGE.md. This is not exhaustive chapter-by-chapter coverage. Twenty-two bibliographic records were verified from local front matter; external records were located for the remaining two, but exact local-file matching is still open.

## Quick start
1. Read `AGENTS.md` and the relevant playbook.
2. Create a project brief from `templates/software/PROJECT-BRIEF.md`.
3. Preview the design-system showcase by opening `showcase/index.html`.
4. Use `packages/tokens/udi.css` and `packages/tokens/components.css` as a starting point, not a mandatory visual style.
5. For the React adapter, run `cd packages/react && pnpm install && pnpm test`.
6. For the Next.js product starter, clone the full repository and follow `templates/software-nextjs/README.md`. The starter currently imports the local `@udi/react` package, so copying only the starter folder will break that workspace-relative dependency.
7. Run static HTML hygiene: `python3 scripts/udi_audit.py showcase/index.html`.
8. Run SEO hygiene: `python3 scripts/udi_seo_audit.py showcase/index.html`.
9. Search book knowledge: `python3 scripts/search_knowledge.py "affordance"`.
10. Rebuild the local corpus/index: `python3 scripts/extract_sources.py` then `python3 scripts/build_knowledge_index.py`.

## Core principles
- Start with audience, user job, context and success metric.
- Separate standards, official guidance, research, heuristics, assumptions and experiments.
- Choose a visual direction intentionally; avoid generic templates and decoration without purpose.
- Design content and interaction together.
- Accessibility, responsive behavior, privacy, security and performance are requirements.
- Inspect rendered output and test behavior; source code alone is not proof.
- Optimize acquisition ethically; no dark patterns or fabricated claims.
- Record limitations and never claim a test passed unless it ran.

## Specialization order
1. Software and frontend engineering (active)
2. Video, reels and motion storytelling
3. Brand, graphic design and presentations
4. Documentation, reports and other content formats
5. Cross-media production workflows

## Repository map
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.github/`: project-level agent entry points
- `skills/udi-creative-engineering/`: reusable agent skill
- `research/`: source register, extracted corpus, notes and searchable index
- `docs/`: operating model, standards, quality gates, toolchain/resource directory and playbooks
- `packages/tokens/`: framework-neutral tokens and CSS starter
- `packages/react/`: reusable React primitives (buttons, fields, alerts, tabs, dialogs, tables, progress and layout)
- `packages/core/`: component contract and future shared utilities
- `templates/software-nextjs/`: Next.js App Router product starter with Playwright + axe tests
- `templates/`: project briefs and starter templates
- `showcase/`: UDI design system reference page
- `benchmarks/`: repeatable evaluation cases
- `scripts/`: extraction, indexing, search and audit utilities

## Global availability
The project is linked at `~/.config/udi`. Global Codex and Gemini instructions reference it, and the UDI agent skill is linked into supported local skill directories. Project-level instructions are also included for Cursor and GitHub Copilot.

## Documentation

- [UDI documentation portal source](templates/software-nextjs/app/docs) — the starter exposes it at `/docs`; guides cover setup, product workflow, research, React components, tokens and quality benchmarks.
- [Contributing guide](CONTRIBUTING.md) — environment setup, privacy boundaries, quality checks and pull-request expectations.
- [Implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md) — completed work and remaining validation gates.
- [Growth measurement](docs/GROWTH-MEASUREMENT.md) and [AI referral measurement](docs/AI-SEARCH-REFERRAL-MEASUREMENT.md).
- [SEO/AEO/GEO playbook](docs/SEO-AEO-GEO-PLAYBOOK.md), [content review template](templates/seo/content-quality-review.md) and [video export presets](templates/video/VIDEO-EXPORT-PRESETS.md).
- [Remotion motion-graphics starter](templates/video/remotion-starter/README.md) — reusable title, lower-third, quote and metric compositions for vertical and landscape video (review Remotion's separate license).
- [Academic mini-project starter](templates/academic-mini-project/README.md) — project brief, report outline, validation/ethics, demo runbook and presentation templates.
- [Local UDI MCP server](integrations/mcp/README.md) — optional read-only tools for source-located research search and context-pack generation.
- [React package release guide](docs/RELEASING-REACT-PACKAGE.md) — SemVer, local tarball distribution and packed-consumer verification.
- [Secure integration patterns](docs/SECURE-INTEGRATION-PATTERNS.md) — server-side identity, authorization, tenant isolation, validation, caching and security test gates.

## Current status
The reusable software foundation is active. The React adapter includes 24 reusable components, a dependency-free form lifecycle/validation hook, a small async QueryClient/useAsyncQuery layer with last-observer cancellation, and a URL-synchronized table-state hook with pure parse/write helpers. It passes type-check/build, 37 server-render assertions, 20 QueryClient assertions, 17 URL-state assertions and 3 form-hook SSR assertions. The Next.js starter includes a component lab, appearance controls, a hackathon landing-page template, a design-and-build resources directory, and 216 Playwright tests across Chromium, Firefox and WebKit (72 per engine). The tests cover route behavior, responsive overflow, automated axe scans across routes and modal states, 320–1440px responsive layout checks, visual screenshot baselines, keyboard navigation, theme persistence, dropdown and command-palette behavior, async query states, DataTable interactions, API parameter validation, searchable single/multi-select controls and enterprise dashboard behavior. The component lab includes a local API-backed server-table example; its static fixture is for integration learning, not production data access. TypeScript, ESLint, and the optimized production build pass. Per-engine Linux screenshot baselines cover the public landing page desktop, workspace desktop/mobile, keyboard-open mobile navigation, component theme controls in light and dark/high-contrast modes, and an open dialog. Fedora-local and Ubuntu-CI Chromium snapshot projects avoid cross-platform rendering drift. CI uses a pinned Ubuntu 24.04 Playwright 1.65.2 container with Noto Sans installed; changes require intentional snapshot review. Automated checks do not certify WCAG conformance, SEO ranking, field Core Web Vitals, physical-device compatibility or assistive-technology behavior. See `docs/IMPLEMENTATION-ROADMAP.md`.

The foundation uses an explicit Noto Sans-first font stack for predictable multilingual typography and consistent visual-regression rendering across supported Linux CI/local environments. The foundation tokens now support system/light/dark themes, high-contrast overrides, and compact density. The Next.js component lab includes live controls to exercise these modes; applications own persistence and preference UX.

The starter now applies saved appearance preferences before first paint, persists them locally, and themes the landing page artwork, navigation, panels, and shared component states. System dark preference is also tested.

The React library now includes a keyboard-operable DropdownMenu action pattern. It supports focus management, disabled items, Arrow Up/Down, Home/End, Escape restoration, and outside dismissal.


The DataTable supports native semantic table markup, sortable columns, client-side global and per-column filters, pagination, page-size selection, loading/error/empty states, optional controlled or uncontrolled row selection, visible-page select-all, and bulk-action callbacks. Server-side filtering, sorting and pagination are parent-controlled; `getSelectedRows(keys)` lets applications resolve server-wide selected records for bulk actions.


The React form toolkit now includes a form-level error summary with focus management and links to invalid controls. The component lab demonstrates local validation and recovery; applications remain responsible for validation rules and submission.


The DataTable now has opt-in controlled server-driven filtering, sorting and pagination. The consuming application owns fetching and query state; the table renders the supplied page and emits state-change callbacks. A local simulated-server example exercises the contract.


The React adapter now includes an async query client with deterministic query-key hashing, in-flight request deduplication, bounded in-memory caching, configurable stale/cache times, retry policy, AbortSignal cancellation, stale-response suppression, cache updates and prefix invalidation. It is intentionally smaller than TanStack Query; persistence, background refetch, mutations and cross-tab sync are not included.


The Next.js component lab now includes a simulated asynchronous query example. Browser coverage verifies loading, successful results, retained cached data during refetch, and query-key changes; it deliberately makes no external API calls.


The component library includes a CommandPalette pattern with native modal-dialog behavior, Ctrl/⌘+K shortcut, grouped searchable commands, keyboard navigation, disabled actions, empty states and focus restoration. The component lab contains a local-only demonstration.


The new `useUrlTableState` hook synchronizes search, sorting, page index and page size with query parameters. It supports configurable parameter names, allowed page sizes/sort keys, refresh restoration, browser Back/Forward, push/replace history modes, and preserves unrelated query parameters and fragments. It is deliberately router-agnostic and does not fetch data or debounce search input.


The form lifecycle hook supports typed values, field errors/touched state, synchronous or asynchronous full-form validation, asynchronous field validation with stale-result suppression, checkbox bindings, duplicate-submit protection, submission status/error recovery and reset. A working component-lab example demonstrates the lifecycle using local simulated validation only.


The software starter now includes a reusable `AppShell` with a persistent desktop sidebar, grouped navigation, explicit active-route state, sticky workspace header, mobile modal navigation drawer, keyboard focus management, skip link and composable page slots. The `/workspace` route demonstrates an enterprise dashboard with responsive KPI cards, project status table, activity feed, weekly priorities and clear sample-data labeling. Projects, Analytics, Team and Settings routes are wired as honest starter surfaces rather than fake live workflows.


A design-quality gate checks 28 semantic, status, badge and focus color pairs against WCAG contrast thresholds. Chromium, Firefox and WebKit each have screenshot baselines for the landing page, workspace desktop/mobile and keyboard-open mobile navigation. Additional tests cover high-contrast dark mode, mobile drawer accessibility, narrow-screen table scrolling and overflow across 320–1440px. These are automated checks, not a substitute for human visual review or assistive-technology testing.


### Production templates
- `/resources` in the Next.js starter provides a curated AI design/coding tool comparison, website-element checklist, practical stack and links to primary standards and official docs.
- `/templates/hackathon` in the Next.js starter provides a responsive project story for hackathon submissions, with explicit placeholders for evidence, demo media, architecture, metrics and team ownership.


## Personal design intelligence

UDI is configured as a personal, local-first design and UI/UX operating system for the owner's own software and creative projects. It is not a generic public-sector product. Use the design-intelligence engine, product UI/UX playbook, agent skill and tool adapters to supply consistent instructions to the AI tools used on a project.

Generate a task-specific context pack:

```bash
python3 scripts/udi_design.py design "Describe your product and UI/UX task" \
  --project /path/to/project --platform web --output /tmp/udi-context.md
```

Modes: `design`, `audit`, `implement`, `critique`, `research`. The pack retrieves relevant short passages from the private local book corpus, injects a bounded selection of topic-specific research syntheses, and includes the local owner design profile when present. Use `--no-profile` before sharing a pack if those preferences should not be sent to a remote AI.

- `docs/DESIGN-INTELLIGENCE-ENGINE.md` — end-to-end design workflow and full UI/UX coverage.
- `research/notes/CHAPTER-SYNTHESIS-COVERAGE.md` — source-to-note mapping for all 24 books, with evidence-scope caveats.
- `docs/FIGMA-TOKEN-WORKFLOW.md` — DTCG token export, Tokens Studio import and read-only round-trip review.
- `research/notes/BOOK-TO-DOMAIN-MAP.md` — how each of the 24 books contributes to design, UX, visual craft, accessibility, content or implementation.
- `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md` — original evidence-backed design rules, locators, application guidance and validation checks.
- `research/notes/VISUAL-CRAFT-CHAPTER-NOTES.md` and `research/notes/RESEARCH-AND-CONTENT-CHAPTER-NOTES.md` — selected source-specific notes with locator and coverage caveats.
- `research/notes/ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md` and `research/notes/TYPE-AND-GRID-DETAIL-NOTES.md` — selected accessibility, frontend, typography and grid notes with locator caveats.
- `research/notes/PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md` — product discovery, ethical choice architecture, reliable product state and specialist-source boundaries.
- `research/notes/INTERACTION-CHAPTER-NOTES.md` — deeper selected evidence from Norman, Krug and About Face on affordances, errors, scanning, user goals, feedback and recovery.
- `benchmarks/` — repeatable cross-model software design cases, paired baseline/UDI protocol and evidence-backed scoring CLI (`python3 scripts/udi_benchmark.py`).
- `docs/AI-TOOL-ADAPTERS.md` — handoff guidance for ChatGPT, Codex, Claude Code, Gemini, Cursor, Copilot, Antigravity, Figma AI/Make, v0 and Penpot.
- `templates/design/` — product brief, UX audit, usability test and design-system specification.

Private PDFs/EPUBs, extracted text, the SQLite index, generated EPUB section index and owner profile remain local and are excluded from Git. A remote AI only receives book excerpts when the owner deliberately supplies a generated context pack.

## Design tokens and Figma handoff

Canonical tokens live in packages/tokens/tokens.json. Generate and verify W3C DTCG token sets for Tokens Studio with python3 scripts/figma_tokens.py export and python3 scripts/figma_tokens.py check. See the Figma token workflow at docs/FIGMA-TOKEN-WORKFLOW.md for import, theme mapping and read-only round-trip review.
