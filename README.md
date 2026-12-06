# Universal Design Intelligence (UDI)

## Featured reel

[30-second vertical UDI introduction](media/reels/udi-library-intro-vertical.mp4) · [Cover](media/reels/udi-library-intro-cover.png) · [On-screen transcript](media/reels/udi-library-intro-vertical-transcript.md)


**A private, local-first Project Design Intelligence Workbench** — it turns a project brief into evidence-backed decisions, an artifact-specific production or implementation plan, and verifiable quality checks. The research library is its evidence base, not the final outcome.

UDI supports the owner's software and creative work: apps/websites, developer tools, AI projects, brand/graphic design, presentations, video/reels and related digital deliverables. It remains a personal workstation tool, not a SaaS product. Start with the [product charter and architecture](docs/PRODUCT-CHARTER-AND-ARCHITECTURE.md), then use the [knowledge index](library/INDEX.md).

## Vision
Help the owner move from brief → relevant evidence → explicit decisions → production/implementation → verification → reusable learning. Software and creative outputs use distinct workflows; a reel is not treated like a dashboard, and a pitch deck gets its own narrative and evidence plan.

UDI does not guarantee “best design”, search rankings, virality, sales or correctness. It makes decisions explicit, uses evidence, defines measurable quality gates and iterates against real user outcomes.

## Current source corpus
The project contains 24 source books (19 PDFs and 5 EPUBs). Searchable text has been extracted locally, including OCR for the scanned Don Norman PDF. The corpus contains 2,445,549 extracted words and 11,288 searchable passages in a local SQLite FTS5 database. PDF page indices are retained; EPUB sources now preserve section-level locators. All 24 sources are mapped to selected source/domain synthesis and operational principles. There are currently 311 concise chapter/major-section synthesis drafts across all 24 source works. Draft coverage is complete at the chapter/major-section level; source-page image verification, exact-edition checks, current standards cross-checks and human review remain separate gates. See research/notes/CHAPTER-SYNTHESIS-COVERAGE.md. Twenty-two bibliographic records were verified from local front matter; external records were located for the remaining two, but exact local-file matching is still open.

## Quick start — use the library
1. Open [`library/INDEX.md`](library/INDEX.md) and select the topic relevant to your project.
2. Read the linked synthesis note and follow its source locators.
3. Check [`RESEARCH-SOURCES.md`](RESEARCH-SOURCES.md) for current official references and version-sensitive guidance.
4. Use [`library/KNOWLEDGE-ENTRY-TEMPLATE.md`](library/KNOWLEDGE-ENTRY-TEMPLATE.md) when adding original research or a reusable pattern.
5. Apply templates only when useful; they are optional aids, not the product.
6. Search the private local book corpus with `python3 scripts/search_knowledge.py "affordance"` (the corpus remains local).

## Core principles
- Start with audience, user job, context and success metric.
- Separate standards, official guidance, research, heuristics, assumptions and experiments.
- Choose a visual direction intentionally; avoid generic templates and decoration without purpose.
- Design content and interaction together.
- Accessibility, responsive behavior, privacy, security and performance are requirements.
- Inspect rendered output and test behavior; source code alone is not proof.
- Optimize acquisition ethically; no dark patterns or fabricated claims.
- Record limitations and never claim a test passed unless it ran.

## Knowledge domains
1. Product thinking, discovery and user research
2. Information architecture, interaction design and usability
3. Visual design, typography, composition and design systems
4. Accessibility, inclusive design and localization
5. Frontend engineering, performance and quality assurance
6. Content design, discoverability and ethical growth
7. Video, motion, presentations and visual communication

Software/frontend is a major knowledge domain, not a mandate to build another application.

## Repository map

The repository is organized around research and reusable design knowledge:

- `library/`: primary reading experience, topic index, applied field guides, editorial standard and entry template
- `research/notes/`: source-specific book notes, cross-source synthesis, chapter coverage and current-standards cross-checks
- `research/ledger/`: bibliographic source register and evidence traceability
- `RESEARCH-SOURCES.md`: living list of official standards and technical references
- `docs/playbooks/`: end-to-end product/UI/UX, creative direction, content, growth, frontend and video/reel practice guides
- `templates/`: optional briefs, audits, test plans and production checklists
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.github/`: instructions and quality automation
- `scripts/`, `integrations/`, `benchmarks/`: optional local retrieval, agent handoff and evaluation utilities
- `packages/`, `showcase/`, `templates/software-nextjs/`: optional implementation references; not the library's purpose

## Global availability

Local agent integrations are optional conveniences. The knowledge library remains readable and useful without installing an agent, running a server or using a specific framework.

## Core library documents

- [Knowledge library index](library/INDEX.md) — start here for topic navigation.
- [Editorial quality standard](library/EDITORIAL-QUALITY-STANDARD.md) — evidence, claim quality and review rules.
- [Knowledge entry template](library/KNOWLEDGE-ENTRY-TEMPLATE.md) — consistent format for new research and patterns.
- [End-to-end design practice](docs/playbooks/END-TO-END-DESIGN-PRACTICE.md) — research through product strategy, IA, interaction, visual design, design systems, accessibility, implementation and release.
- [Video and reels playbook](docs/playbooks/VIDEO-AND-REELS-PLAYBOOK.md) — scripting, storyboards, rights, capture, editing, audio, captions, export, publishing and measurement.
- [Product charter and architecture](docs/PRODUCT-CHARTER-AND-ARCHITECTURE.md) — canonical scope, workflows, system architecture and success measure.
- [Project scope and implementation audit](docs/validation/PROJECT-SCOPE-AND-IMPLEMENTATION-AUDIT-2026-12-06.md) — repository findings, revised priorities and architectural boundaries.
- [Implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md) — actual coverage, completed work and unresolved validation.
- [Applied design patterns and anti-patterns](research/notes/APPLIED-DESIGN-PATTERNS-AND-ANTI-PATTERNS.md) — decision-oriented patterns with trade-offs, accessibility and validation checks.

## Current status

UDI now has a knowledge-first charter, a topic index, a 24-source coverage map, a source register, an editorial standard and applied guides for end-to-end product/UI/UX, visual direction, interaction states, visual hierarchy, information architecture, forms, design review and video/reel production. The 24-book corpus and extracted text remain private local research inputs; public notes are original concise synthesis drafts, not exhaustive reproductions or proof that every source claim has been independently human-reviewed.

Supporting code, design tokens, templates and agent adapters remain available as optional references. Their presence does not make UDI an application or guarantee that a design generated with it will be usable, accessible or visually effective. See the roadmap for remaining source-page verification, human review and exact supplied-file provenance. Device, assistive-technology and participant testing apply only when evaluating optional software interfaces; they are not prerequisites for the knowledge library.

## Optional agent-assisted retrieval

UDI is a personal design and creative knowledge library for the owner's projects. It is not an application, SaaS platform or generic public-sector product. Its research, source-linked synthesis and practical guides are the primary deliverable. Optional scripts and agent adapters can retrieve relevant knowledge for a project, but are not required to use the library.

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
