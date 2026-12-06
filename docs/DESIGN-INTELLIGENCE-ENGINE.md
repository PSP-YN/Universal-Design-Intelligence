# UDI Design Intelligence Engine

> Scope and architecture authority: [Product Charter and Architecture](PRODUCT-CHARTER-AND-ARCHITECTURE.md). This document describes the detailed interactive-software workflow; use the matching creative playbook for non-software outputs.

**Purpose:** a personal design and creative knowledge library for the owner's projects. Research, source-linked synthesis, practical patterns and decision guides are the primary deliverables. This is not an application, SaaS platform or generic template catalogue. Optional local scripts and agent adapters retrieve relevant material from the private evidence corpus; they are conveniences, not the library's purpose. Source files, extracted text and the SQLite index must remain local and untracked.

## Operating promise

UDI organizes structured knowledge, evidence, practical workflows, reusable design standards and quality checks so the owner or an AI tool can apply them to a project. Optional context-generation utilities package selected material for a task. It does not magically upgrade a model's underlying capability, guarantee a perfect design, or replace real users. It improves the inputs, decision process, implementation constraints and verification loop around that model.

## The end-to-end design loop

1. **Understand** — identify the product, audience, real user, environment, ability/access constraints, user goal, business/project goal and evidence gaps.
2. **Research** — inspect the existing project and its users; retrieve relevant passages from the local book corpus; check current primary standards and platform documentation where details may have changed; inspect competitor patterns only as evidence, never as a design to copy blindly.
3. **Frame** — define problem statement, jobs/tasks, primary and secondary journeys, information architecture, content model, constraints, risks and measurable success criteria.
4. **Explore** — generate meaningfully different concepts, not superficial colour variants. Compare task fit, clarity, distinctiveness, complexity, accessibility, feasibility and risks. State assumptions.
5. **Direct** — select a visual and interaction direction. Specify brand personality, visual references, layout principles, type system, colour roles, grid, density, imagery, icon style, motion language and responsive behavior.
6. **Specify** — create flows, wireframes, screen inventory, component inventory, design tokens, component states, content rules, responsive rules and acceptance criteria. Include empty/loading/error/success/disabled/permission/offline states where relevant.
7. **Build** — implement with the target project's existing stack and conventions. Use semantic HTML and native platform behavior first. Reuse components only when they fit the task.
8. **Inspect** — review actual rendered screens at target viewports, zoom levels and input modes. Check real content, long text, localization, loading and failure conditions.
9. **Validate** — run functional, keyboard, accessibility, responsive, performance, content and security checks appropriate to risk. Test representative tasks with people when possible.
10. **Iterate** — rank issues by severity, frequency, user impact and evidence. Fix root causes, rerun checks and record what changed.

## Decision hierarchy

1. Safety, privacy, user control and legal/platform constraints.
2. Correct task completion and data correctness.
3. Comprehension, accessibility and error recovery.
4. Reliability, responsiveness and performance.
5. Information hierarchy and interaction consistency.
6. Visual quality, brand differentiation and craft.
7. Novelty, animation and decorative effects.

Never sacrifice a higher item for a lower one. Conversion design must be honest: no dark patterns, fake scarcity, fabricated testimonials, manipulative defaults or deceptive consent.

## Full UI/UX coverage map

### Product and UX strategy
Problem framing; stakeholder goals; jobs-to-be-done; user segments/personas grounded in evidence; assumptions; competitor analysis; product positioning; feature prioritization; task models; success metrics; ethical research; privacy and trust.

### Research and validation
Research plans; interview guides; contextual inquiry; observation; surveys when appropriate; diary studies; analytics review; heuristic evaluation; usability testing; accessibility research; synthesis; affinity mapping; journey maps; service blueprints; opportunity mapping; experiment design; evidence confidence.

### Information architecture and content
Navigation models; taxonomy; hierarchy; search and filtering; onboarding; forms; progressive disclosure; wayfinding; content models; plain language; localization; multilingual and RTL support; microcopy; error prevention and recovery; empty states; notifications; documentation and help.

### Interaction design
Affordances and signifiers; mapping; feedback; constraints; mental models; state transitions; input modes; keyboard/focus; touch and pointer; drag/drop alternatives; undo; confirmations; destructive actions; permissions; authentication; session expiry; latency; offline; resilience; responsive interaction; motion and reduced motion.

### Visual and graphic design
Composition; grids; alignment; spacing; hierarchy; typography; line length; color systems; contrast; shape; density; iconography; illustration; imagery; data visualization; elevation; borders; texture; brand expression; art direction; visual consistency; anti-pattern detection.

### Design systems
Primitive and semantic tokens; themes; modes; typography/spacing/color scales; component anatomy; variants; states; composition; responsive behavior; accessibility contracts; naming; documentation; Figma libraries; code parity; governance; versioning; migration; contribution rules.

### Inclusive and accessible design
WCAG 2.2 AA as a baseline where applicable; semantic HTML; accessible names; keyboard operation; visible focus; screen-reader structure; contrast; zoom/reflow; target size; captions/transcripts; cognitive load; plain language; reduced motion; color independence; localization; disability-led testing. Automated tools are not certification.

### Frontend and platform experience
Semantic HTML; CSS layout; responsive/fluid systems; React/framework architecture; component state; forms; routing; data loading; error boundaries; SSR/SSG; hydration; animation; image/font delivery; browser support; PWA/offline; native mobile conventions; cross-platform trade-offs.

### Quality and optimization
Functional tests; visual regression; accessibility scans and manual checks; responsive matrix; performance budgets; Core Web Vitals; runtime errors; security/privacy review; SEO and metadata; content quality; analytics taxonomy; funnels; experimentation; retention; support burden; maintainability.

## Design brief output contract

Every substantial project should have:

- Product and context summary; audience and primary task.
- User problem and evidence level (observed, researched, inferred, assumed).
- Platform, devices, input modes, languages and accessibility needs.
- Scope, non-goals, constraints, dependencies and risks.
- Task flows and information architecture.
- Visual direction with rationale and explicit anti-goals.
- Token and component plan.
- Screen/state inventory, including responsive and failure states.
- Content/microcopy principles.
- Technical implementation plan.
- Accessibility, performance, functional and visual acceptance criteria.
- Open questions and validation plan.

Do not invent personas, user research, product metrics, customer quotes or competitive facts. Mark hypothetical material as a hypothesis.

## Visual direction quality bar

A visual direction is not “modern” or “clean” by itself. Specify:

- Distinctive visual thesis and intended emotional tone.
- Primary/secondary hierarchy and content density.
- Type families/fallbacks, scale, weights, line heights and measure.
- Semantic color roles and contrast checks in every theme/state.
- Grid, max widths, responsive behavior and spacing rhythm.
- Surface, border, radius and elevation logic.
- Icon/illustration/image art direction and asset rules.
- Motion purpose, timing principles and reduced-motion fallback.
- Realistic content and data density; no lorem ipsum in final review.

Do not default to a generic white SaaS page, purple/blue gradient, oversized cards, gratuitous glass effects or decoration that weakens information hierarchy. These are anti-defaults, not universal bans: use a pattern only when the product rationale supports it.

## Component/state completeness

For each interactive component document: purpose; semantic element/role; accessible name; keyboard behavior; pointer/touch behavior; focus behavior; controlled state; validation; loading; success; empty; error; disabled; permission; offline/latency behavior; responsive behavior; reduced motion; analytics event where useful; test cases. Prefer native controls unless a custom control provides a demonstrable benefit and can meet the full interaction contract.

## Design critique protocol

Review in this order:
1. Can a first-time user identify the page purpose and primary action?
2. Can they complete the primary task without guessing or memorizing hidden rules?
3. Do labels, affordances and behavior agree? Is feedback timely and recoverable?
4. Is information hierarchy clear under scanning and at realistic content density?
5. Does the interface work at narrow widths, zoom, keyboard and touch?
6. Are all states designed, not only the happy path?
7. Is the visual system coherent and differentiated without sacrificing clarity?
8. Are performance, content, privacy and security acceptable for the context?
9. What evidence supports each critique? What is only a hypothesis?
10. What are the highest-impact fixes and how will each be verified?

## Evidence and source discipline

Use `python3 scripts/udi_design.py research "topic"` to retrieve relevant local book passages. The tool returns short excerpts with source names and locators plus bounded, task-relevant synthesis notes and practical field guides from `research/notes/` and `library/`. It prioritizes visual hierarchy, information architecture, form design, interaction-state recovery and design-review guidance when the task calls for them. Use retrieved material as research leads, not unquestionable truth, and open the full source note or guide when deeper coverage is required. Cite book/source and locator in design notes. Verify technical standards and fast-changing practices against current official sources. Distinguish STANDARD, OFFICIAL GUIDANCE, RESEARCH, PRACTICE, HYPOTHESIS and PROJECT DECISION. Do not claim all books have been read cover-to-cover: extraction/indexing is complete for the current 24-book corpus, while complete chapter-level synthesis and edition verification remain ongoing.

## Owner-specific design profile

When `local/OWNER-DESIGN-PREFERENCES.md` exists, the prompt generator includes it in generated context packs. This file captures the owner's durable design preferences and project constraints without turning them into universal rules for every audience. It is gitignored. Use `--no-profile` when the context pack will be sent to a remote AI and the owner does not want those preferences included. Project-specific requirements always override defaults when supported by user research and product constraints.

## AI tool interoperability

The same canonical brief, constraints, evidence notes, design tokens and acceptance criteria should travel with the task across ChatGPT, Codex, Claude Code, Gemini, Cursor, GitHub Copilot, Figma AI/Make, v0, Penpot and other tools. Tool-specific files should point to this contract rather than fork conflicting rules. Before asking a model to generate UI, provide:

1. Project brief and relevant existing implementation.
2. UDI design-engine rules and task-specific playbook.
3. Retrieved evidence passages and current official references where needed.
4. Visual direction and anti-goals.
5. Screen/state inventory and component contracts.
6. Acceptance criteria and test instructions.

Ask the model to inspect before editing, explain trade-offs, implement working interactions, verify rendered output and report untested areas. Never assume an AI tool has read the private local books unless relevant excerpts are actually supplied in its context.

## Personal-use privacy boundary

The local book corpus, extracted passages, index, private project briefs, API credentials, screenshots with personal data and private project data stay local unless the owner explicitly chooses otherwise. Public GitHub commits may contain generic framework rules and code, but must not contain books, extracted book text, the SQLite corpus, credentials or personal project data. Never publish, deploy, connect a remote service or send project data to a third-party AI without the owner's authorization and the tool's actual privacy settings being understood.
