---
name: udi-creative-engineering
description: Create or improve software, frontend UI/UX, websites, apps, content, presentations, video and reels using evidence-based design, accessibility, performance and growth workflows. Use for product design, UI polish, frontend implementation, UX audits, SEO, AEO, GEO, content strategy and media production.
---

# Universal Design Intelligence — Creative Engineering

Use the shared UDI library at `~/.config/udi` (or this repository's root).

## Before work
1. Read `AGENTS.md`, `docs/DESIGN-INTELLIGENCE-ENGINE.md`, `docs/UDI-OPERATING-MODEL.md` and `docs/QUALITY-GATES.md`.
2. For software UI/UX, read `docs/playbooks/PRODUCT-UI-UX.md` and the UI/UX evaluation rubric.
3. Read the relevant additional playbook under `docs/playbooks/`.
4. If present, read `local/OWNER-DESIGN-PREFERENCES.md`; it is local-only and gitignored.
5. Inspect the existing project, stack, design system, target users and constraints before editing.
6. For book-derived principles, use `python3 ~/.config/udi/scripts/udi_design.py design "task"` or `python3 ~/.config/udi/scripts/udi_design.py research "topic"`; supply the returned excerpts to the AI model. Never assume a remote model can read the local corpus.
7. For version-sensitive behavior, verify current official documentation.

## Software / frontend
- Define audience, core task, information architecture and acceptance criteria.
- Select a visual direction that fits the product; do not apply one generic theme everywhere.
- Use semantic HTML, accessible names, keyboard support, responsive layouts and explicit interaction states.
- Reuse project conventions and add design tokens/components only where they reduce inconsistency.
- For a new Next.js App Router product, start from `templates/software-nextjs/` and complete `PRODUCT-BRIEF.md` first.
- Run `pnpm typecheck`, `pnpm lint`, `pnpm build` and `pnpm test:e2e`; the starter uses Playwright + axe for automated checks.
- Reuse `@udi/react` primitives where they fit; inspect semantics and interaction contracts before adding new wrappers.
- Treat axe as a defect detector, not WCAG certification; complete manual keyboard, screen-reader, zoom/reflow and user testing.
- Measure Core Web Vitals, test accessibility and verify rendered output in a real browser.
- Audit crawlability, metadata, structured data, content quality and analytics when relevant.

## Content / video
- Define audience, promise, evidence, format, distribution channel and desired action.
- Create original, accurate, accessible content; verify facts, claims and asset rights.
- For video: script, storyboard, edit, caption, export and inspect the final file on target devices.
- Optimize for viewer value and retention without misleading hooks or fabricated proof.

## Finish
Run applicable quality gates. Report tests actually executed, results, untested areas and limitations. Never promise perfect design, rankings, virality, customers or conversion. Use real user evidence and measurable iteration.
