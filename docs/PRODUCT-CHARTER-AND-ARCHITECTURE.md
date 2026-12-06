# UDI — Product Charter and Architecture

**Decision, 2026-12-06:** UDI is a private, local-first **Project Design Intelligence Workbench**. The library remains its evidence base, but the product outcome is helping the owner move from a project brief to sound decisions, production, and verifiable quality—not accumulating books, templates, components, or dashboards.

## 1. The problem UDI solves

Project work repeatedly requires the same expensive loop: understand the task and audience, find relevant knowledge, translate it into decisions, produce the artefact, inspect the real result, and fix what fails. Notes and generic AI prompts do not reliably connect those stages or preserve why a decision was made.

UDI should reduce that context-switching and prevent avoidable quality failures by giving the owner a reusable, evidence-backed workflow across software and creative projects.

## 2. Who and what it is for

- **User:** the owner, working alone or with AI coding/design/creative tools.
- **Primary work:** the owner's software products, developer tools, AI/automation projects, websites/apps, brands, graphics, presentations, videos/reels and related digital deliverables.
- **Operating context:** personal workstation, private source corpus, free/open-source-first tools where practical, existing project stack retained.
- **Not a public product:** no SaaS, accounts, multi-tenant data, billing, public community, hosted corpus, mobile app or JARVIS integration.

## 3. Product promise

For a concrete task, UDI should produce:
1. A clear problem, audience, outcome and constraint brief.
2. A small, relevant set of source-backed principles and current official references.
3. Explicit decisions, assumptions, risks and trade-offs.
4. An artifact-specific design/production/implementation plan.
5. Acceptance criteria and a verification checklist.
6. A review record that captures what worked, failed and should change next time.

UDI is decision support, not autonomous authority. It must not invent user research, metrics, citations, source reviews, rights, accessibility conformance or production capability.

## 4. Core workflows

| Workflow | Output | Quality proof |
|---|---|---|
| Discover / research | Problem framing, evidence, user/task model, opportunity and assumptions | Source traceability; research evidence distinguished from hypotheses |
| Design software | Flows, IA, interaction states, visual direction, tokens and component/screen specification | Task coverage, responsive inspection, keyboard/accessibility and functional checks |
| Build / improve software | Implementation plan, scoped code changes and test plan | Existing-stack preservation, automated tests and rendered behavior |
| Produce creative work | Artifact-specific brief, concept, script/slide outline/layout/asset plan, production and export requirements | Claim/asset rights, legibility, narrative, format and platform QA |
| Audit / critique | Ranked findings with location, evidence, impact and repair | Reproducible checks and before/after verification |
| Learn / reuse | Decision log, evaluation notes and reusable principles | Outcomes and limitations recorded; no unsupported generalization |

A request can contain multiple artefacts (for example, a reel and pitch deck). UDI must create a separate workflow and acceptance checklist for each instead of silently choosing one.

## 5. Architecture — local-first and deliberately small

```text
Private source files + official references + owner-authored knowledge
                         |
                         v
            Evidence register / source locators
                         |
                         v
        Local extraction + SQLite FTS retrieval
                         |
                         v
      Task + artifact classification / evidence routing
                         |
                         v
       Bounded project context and decision brief
                         |
                         v
    Existing AI/design/dev/creative tools + owner
                         |
                         v
      Inspect -> verify -> review -> decision log
                         |
                         +----> update reusable knowledge
```

- **Knowledge layer:** Markdown is the durable, inspectable source of truth. Private PDFs/EPUBs, extracted text, SQLite and owner preferences remain local and gitignored.
- **Retrieval layer:** Python CLI and SQLite FTS5; bounded excerpts with source and locator; domain-specific notes; official documentation for changing technical requirements.
- **Orchestration layer:** artifact-aware context packs and optional read-only stdio MCP adapter. No public server or autonomous write access by default.
- **Execution layer:** ChatGPT/Codex/Claude/Gemini/Cursor/Figma and the owner's existing tools. UDI supplies context and checks; it does not pretend those tools have capabilities they lack.
- **Verification layer:** deterministic tests, rendered inspection, source/claim review and owner acceptance, with explicit states for untested work.

## 6. Evidence model

Every reusable recommendation should identify its type (standard, official guidance, research, practitioner heuristic, hypothesis or project decision), source/edition/date, locator, applicability, confidence, counterexample or limitation, validation method and review state. Source-text, figure and claim review are separate. A populated locator is not a verified claim. A book is not a current technical standard.

Private book content must not be committed or redistributed. Keep synthesis concise and original, cite sources, and check rights before publishing third-party assets or long excerpts. The repository's MIT license covers the repository's own eligible code/docs only; it does not grant rights to source books or third-party media.

## 7. Scope boundaries

**Core:** evidence quality, task routing, artifact-specific briefs, useful playbooks, local retrieval, privacy, reproducible quality gates, learning from reviewed outcomes.

**Supporting/frozen unless a real project needs them:** React primitives, Next.js starter, Remotion starter, showcase, tokens, MCP adapter, templates and demo reel. Maintain what is used; do not expand these merely to increase feature count.

**Explicitly excluded:** SaaS/backend/auth, public hosting of private knowledge, phone app, JARVIS integration, generic template marketplace, autonomous publishing or irreversible actions without owner approval.

## 8. Product principles and non-goals

- Relevance over volume; one strong source-backed answer beats a 20-book context dump.
- Specific workflows over one universal prompt; video production is not a dashboard design task.
- Evidence over confident prose; mark missing data and conflicts.
- Project fit over fixed visual taste; owner preferences are defaults, not mandatory brand rules.
- Verify artefacts, not intentions; source code or a generated prompt is not proof of quality.
- Automate repeatable low-risk work; require approval for destructive, public, financial, privacy-sensitive or irreversible actions.
- No guarantee of “perfect” design, WCAG conformance, conversion, search ranking, virality or model superiority.

## 9. North-star measure

**Verified project outcomes per unit of owner effort.** Track whether UDI helped a real project reach its stated acceptance criteria, how much rework it avoided, which recommendations were accepted/rejected, and what evidence supports that result. Do not use number of books, files, templates, components or generated tokens as success metrics.

## 10. Definition of done

A UDI capability is accepted only when it solves a named owner workflow, retrieves relevant and bounded evidence, preserves provenance/privacy, produces the correct artifact-specific output, has regression tests, and reports limitations honestly. Optional components are not core acceptance blockers unless the owner actively uses them in a real project.
