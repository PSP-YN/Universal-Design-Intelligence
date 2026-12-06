# UDI Project Intelligence Workbench Roadmap

**Scope:** UDI is a private, local-first Project Design Intelligence Workbench. Its private research library is the evidence base; its primary outcome is moving the owner from a project brief through artifact-specific decisions and production to verifiable quality checks. See the [Product Charter and Architecture](PRODUCT-CHARTER-AND-ARCHITECTURE.md). Supporting packages/starters are frozen unless a real project needs them.

**Single source of truth for open work:** [Canonical Remaining-Work Register](validation/REMAINING-WORK-REGISTER.md). This roadmap intentionally avoids duplicate checkbox backlogs. Historical implementation detail remains in [Build Log](BUILD-LOG.md).

## Current state — 2026-12-06

### Knowledge corpus
- 24 private source works: 19 PDFs and 5 EPUBs.
- 2,445,549 extracted words and 11,288 indexed passages in the local SQLite FTS5 database.
- 311 chapter/major-section synthesis drafts across all 24 works.
- 271 chapter/section locator candidates in the latest corpus audit (311 synthesis-manifest rows; these are different counts).
- 34 operational design principles, cross-source patterns, source identity/edition records, research notes and reusable design playbooks.
- Seven additional creative-domain playbooks: brand identity, graphic design, presentation/pitch decks, motion, audio/voice, illustration/iconography and social publishing.
- Private books, extracted text, SQLite index and owner preferences remain local and excluded from Git.

### Retrieval and tooling
- Local search and task-specific context generation with bounded excerpts and topic-aware routing.
- Creative-domain playbooks are connected to retrieval; regression tests cover all seven domains.
- Read-only MCP adapter exposes bounded source-located search, context and topic tools.
- Supporting reference assets include the React component package, Next.js starter, Remotion starter, design tokens, visual showcase and intro reel.

### Latest verification evidence
- Corpus audit: 24/24 sources present; 2,445,549 words; 11,288 passages; 271 locator candidates; zero missing files; SQLite integrity OK.
- Python suite: 86 tests passed and 6 optional MCP tests skipped in the base environment; the separate MCP environment passed all 6 MCP tests at the earlier full-suite checkpoint.
- React package: build/typecheck passed; 42 SSR assertions, 20 QueryClient assertions, 17 URL-state assertions and 3 form-hook SSR assertions passed.
- Next.js starter: TypeScript and ESLint passed locally.
- Remotion starter: TypeScript passed locally.
- Design tokens: 28 contrast checks passed; Figma token exports are current.
- Markdown: 188 local links and heading anchors checked with zero errors.
- GitHub Actions [run 47638481373](https://github.com/PSP-YN/Universal-Design-Intelligence/actions/runs/47638481373): all four jobs passed (React library, MCP adapter, Remotion starter and Next.js starter, including Playwright and rendered-route viewport audit).

Automated checks do not constitute human source verification, formal WCAG conformance, real-user validation or proof that every recommendation is correct.

## Core acceptance still open

The following are the only active blockers to calling the research library fully accepted:

1. Review the 311 synthesis drafts against the private source passages and record reviewer/date/status.
2. Verify OCR-derived Don Norman headings and page mapping against page images.
3. Inspect the relevant diagrams and examples in the image-heavy grid books.
4. Verify flagged physical-page candidates in the PDFs.
5. Resolve exact supplied digital revision/printing for Refactoring UI and The Mom Test, or retain a clearly documented provenance exception.
6. Audit high-priority claims for attribution, locator precision, applicability, counterexamples, currentness, copyright-safe paraphrase and validation criteria.
7. Complete owner acceptance tests UDI-01 through UDI-05 and retain evidence.
8. Re-run the private corpus audit when the local corpus changes.

See CORE-01 through CORE-08 in the [remaining-work register](validation/REMAINING-WORK-REGISTER.md) and use the [311-entry review manifest](../research/ledger/SYNTHESIS-REVIEW-MANIFEST.csv) to record source review. The manifest is deliberately not pre-marked as verified.

## Optional tracks — only when a real project needs them

- Manual screen-reader, keyboard, zoom/reflow and physical-device evaluation of the optional UI components and starters.
- Real-user usability sessions for a defined audience and task.
- Figma Variables/Tokens Studio live-file round-trip.
- Paired baseline-versus-UDI trials in at least two real AI tools, with identical prompts and human-reviewed scorecards.
- Public showcase deployment, custom domain, indexing, analytics and structured-data validation.
- Virtualized tables, backend/authentication examples, provider-specific integrations or package publication after requirements and release ownership are defined.
- Additional creative disciplines or specialist playbooks based on actual project demand.

These optional tracks are not blockers for the personal Markdown/research library. Mobile app development, phone validation and JARVIS integration are not part of the library baseline.

## Explicit exclusions

- Do not upload or commit the private PDFs, EPUBs, extracted source text, SQLite index or owner-only preferences.
- Do not turn UDI into a SaaS/backend/authentication product by default.
- Do not add components, dashboards or integrations merely to increase feature count.
- Do not claim exhaustive human review, formal accessibility conformance, design quality guarantees, conversion, virality or benchmark superiority without corresponding evidence.

## Revised implementation direction

1. Finish the evidence model and source/claim review; do not expand the corpus until quality gates improve.
2. Make retrieval artifact-aware and evaluate relevance on representative software, brand, media and presentation briefs.
3. Add a project decision/evaluation record so accepted/rejected recommendations and outcomes feed future retrieval.
4. Improve the CLI/MCP handoff only where it removes repeatable owner friction; no new hosted backend or dashboard.
5. Keep React/Next/Remotion assets stable and testable, but do not expand them as product features.
6. Add an optional local UI only after CLI/context-pack workflows prove insufficient in repeated real projects.

## Maintenance sequence

For each future change: inspect the relevant source and project context; define a concrete use case; verify current official guidance when technical behavior may have changed; update the relevant playbook; add a regression check where practical; run the focused checks and full quality gates; update the canonical remaining-work register with evidence. Avoid creating a second backlog.
