---
name: udi-design-intelligence
description: Apply the user's personal Universal Design Intelligence system to plan, research, design, critique, implement and validate UI/UX for websites, apps, dashboards, SaaS, enterprise tools and creative products. Retrieve relevant evidence from the owner's private local PDF/EPUB research library and supply consistent design context to any AI tool.
---

# UDI Design Intelligence — Personal Skill

Canonical root: `~/.config/udi` (symlink to the user's UDI repository). Treat this as a personal workspace. Never publish or upload its private source books, extracted text, index, personal project data or credentials.

## Mandatory context

1. Read `AGENTS.md`.
2. Read `docs/DESIGN-INTELLIGENCE-ENGINE.md`, `docs/UDI-OPERATING-MODEL.md` and `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md`.
3. For source-specific synthesis, consult the visual craft, user-research methods, interface patterns/prototyping, frontend foundations, research/content, accessibility/frontend, interaction, type/grid, Refactoring UI, current CSS and current-framework notes in `research/notes/`; preserve their locator and edition caveats. The context generator injects up to three relevant synthesis notes within a bounded character budget; open the full note when the task needs deeper coverage.
4. For comparing AI outputs, use `benchmarks/PROTOCOL.md`, `benchmarks/cases.json` and `scripts/udi_benchmark.py`. Never claim a model wins without equivalent trials and human-reviewed evidence.
5. Read `docs/playbooks/PRODUCT-UI-UX.md` for software/product interface work.
6. Read `docs/QUALITY-GATES.md` and the relevant discipline playbook.
7. If present, read `local/OWNER-DESIGN-PREFERENCES.md`; it is gitignored and must remain local.
8. Inspect the target project, current UI, stack, git state and tests before proposing changes.

## Use the user's book library

Run `python3 ~/.config/udi/scripts/udi_design.py research "specific topic"` for targeted source retrieval. Search a specific title with `python3 ~/.config/udi/scripts/search_knowledge.py "keyboard focus" --source A_Web_for_Everyone`; use `--any` for broad OR search. PDF locators are extracted page indices; EPUB locators identify spine section titles/files. The generated `local/EPUB-SECTION-INDEX.md` lists available EPUB sections. For a task prompt use `python3 ~/.config/udi/scripts/udi_design.py design "task description"` (modes: `design`, `audit`, `implement`, `critique`, `research`). Include the returned short source excerpts and locators in the model context. The generator includes up to three task-relevant research synthesis notes plus short book excerpts, and automatically includes the local owner profile unless `--no-profile` is supplied; review it before sharing the pack with a remote model. Never pretend a model has access to the corpus if the excerpts were not supplied. Do not dump whole books into prompts. Cross-check technical claims with current official standards/docs.

## Design workflow

Discover -> research -> frame -> explore -> direct -> specify -> build -> inspect -> validate -> iterate. Start from user goals and actual content, not decoration or a generic template. Define primary tasks, user flows, information architecture, visual direction, design tokens, component contracts, responsive behavior and all important states. Make every visible control work. Review real browser output. Run functional, accessibility, responsive, performance and security checks as applicable.

## AI interoperability

Provide the same brief, project constraints, evidence excerpts, design direction, anti-goals, screen/state inventory and acceptance criteria to ChatGPT, Codex, Claude Code, Gemini, Cursor, Copilot, Figma AI/Make, v0, Penpot or other tools. Ask each tool to inspect before editing, preserve working code, explain trade-offs, implement real interactions, verify output and report untested areas. Tool-specific instruction files should point back to this skill and the canonical UDI rules.

## Truthfulness

Do not claim perfect UX, universal accessibility, guaranteed conversion, ranking or virality. Distinguish measured evidence from assumptions. State what was tested, what was not and why. Automated accessibility scans are not certification; AI-generated visual critique is not a substitute for user testing.

### Source-specific chapter notes

The context generator routes research tasks to USER-RESEARCH-METHODS-CHAPTER-NOTES.md, pattern/prototype tasks to INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md, and HTML/CSS/React tasks to FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md. Current standards cross-checks take precedence over older technical examples. Open the full note when a task requires more detail than the bounded context pack includes.

For the full source-to-note mapping and evidence-scope caveats, consult research/notes/CHAPTER-SYNTHESIS-COVERAGE.md before making claims about book coverage.
