# UDI Toolchain and Resource Directory

Last reviewed: 6 December 2026. Tool features and pricing change; verify current plan limits before committing to a paid workflow.

This guide is a practical directory, not an endorsement ranking. Use the smallest toolset that completes the job. AI output is a draft until it is inspected, tested and reviewed.

## Recommended workflow

1. **Understand the problem** — interview or observe target users, map their current task, identify constraints and define one measurable outcome.
2. **Research** — check primary sources, competitors, platform requirements and existing design patterns. Record URLs, dates, evidence and uncertainty.
3. **Structure** — define sitemap, user journeys, page inventory, content hierarchy, data model and error/offline states.
4. **Design** — establish visual direction, tokens, typography, responsive behavior and component states in a design tool or directly in code.
5. **Prototype** — test the riskiest interaction with realistic content and representative users before expanding scope.
6. **Build** — use the existing repository and stack, reuse components, keep secrets server-side and implement real workflows.
7. **Verify** — run type checks, lint, unit/integration/E2E tests, accessibility scans, responsive checks, security review and performance measurements.
8. **Release and learn** — deploy a preview, review on real devices, collect privacy-aware feedback, measure task completion and iterate.

## AI tools: choose by job

| Tool | Best use | Important limitation / control |
|---|---|---|
| **ChatGPT** | Product framing, research synthesis, architecture options, UX critique, copy, debugging plans and code review. Use Work/Codex where available for repo-level execution. | Verify sources, code and generated claims. Do not treat a plan or answer as an executed change. |
| **OpenAI Codex** | Agentic coding in a local repository or cloud workflow; inspect, edit, run commands and test. | Review diffs and command permissions; keep Git checkpoints and run tests yourself. |
| **Claude Code** | Multi-file implementation, debugging, refactoring, tests, terminal and Git workflows. | Requires an eligible account/provider setup; review all changes and tool permissions. |
| **Cursor** | IDE-based codebase navigation, edits, agent tasks and iteration inside an existing project. | Agent quality depends on repository context and rules; run project checks after edits. |
| **Gemini CLI** | Open-source terminal agent for coding, research and local project workflows. | Check current model quotas and CLI compatibility; inspect tool permissions and output. |
| **Figma AI / Figma Make** | Generate and refine design concepts, interactive prototypes and UI from prompts or existing design files. | A prototype is not automatically production code; check seat/plan limits, export, accessibility, responsive behavior and asset rights. |
| **v0** | Rapid React/Next.js UI and full-stack prototypes; can work from prompts, screenshots, Figma and GitHub projects. | Generated code needs architecture, security, data and accessibility review. It is not a substitute for product validation. |
| **Lovable / Bolt / Replit Agent** | Fast prompt-to-app exploration, especially when a hosted preview is useful. | Check export, Git ownership, backend/security model, usage limits and lock-in before choosing for a long-lived product. |

### Practical selection

- **Best no-cost / local-first starting point:** UDI + VS Code or your existing IDE + Git + browser devtools + Playwright + axe-core + Lighthouse. Add an AI coding agent only if you have access and it materially speeds up the work.
- **For design-first work:** Figma or open-source Penpot for layout, components and prototypes; connect the design to the codebase through a supported MCP or handoff workflow.
- **For rapid UI exploration:** Figma Make or v0, then bring the result into a real Git repository and validate it.
- **For codebase-level implementation:** Codex, Claude Code, Cursor or Gemini CLI. Pick one primary agent; multiple agents are useful only when tasks can be isolated and reviewed.
- **For learning:** use ChatGPT to explain the architecture and individual code paths, then reproduce the steps manually. Do not submit code you cannot explain or maintain.

No single tool is best for every stage. Check current pricing, usage caps, data retention, model availability and commercial-use terms before uploading confidential material.

## Website and application elements checklist

A public website does not need every item below. Include elements that support the user's actual task.

### Product foundation
- Clear audience, value proposition and primary task
- Sitemap and page purpose; one primary action per important page
- Credible proof: source links, product screenshots, real demo, author/team and contact route
- Clear privacy, terms, support and ownership information where relevant

### Landing page
- Descriptive title, concise hero headline and useful subheading
- Primary CTA with a real destination; secondary CTA only when useful
- Product image, working preview or short captioned demo
- User problem, solution, key capabilities and differentiated evidence
- How it works, integrations/compatibility and transparent limitations
- Trust signals only when genuine: customer evidence, security details, maintainers, source code
- Pricing or access conditions when applicable; no fake testimonials or fabricated metrics
- FAQ for genuine objections; final CTA and complete footer

### Application shell
- Skip link, semantic landmarks, page title and predictable navigation
- Responsive navigation, active location and clear account/context controls
- Search and filters only when the information architecture needs them
- Consistent tokens and reusable components
- Loading, empty, success, error, offline, permission-denied and disabled states
- Forms with labels, instructions, validation, recovery and confirmation
- Data tables with sorting/filtering/pagination semantics and narrow-screen strategy
- Undo/confirmation for destructive actions; useful audit/history where appropriate
- Accessible dialogs, menus, comboboxes and keyboard behavior

### Content and discoverability
- Plain-language headings and scannable sections
- One H1 per page as a practical convention; meaningful heading order
- Unique title/description, canonical URL, language and social metadata
- Descriptive internal links, image alt text and captions/transcripts for media
- Sitemap and robots policy matching the real deployment
- Structured data only when it accurately represents visible content
- Useful original content and sources; do not promise SEO/AEO/GEO rankings

### Engineering and operations
- Mobile-first responsive layout, zoom/reflow and real device checks
- Performance budgets; responsive images, deliberate fonts and limited JavaScript
- Authentication and authorization enforced on the server
- Input validation, rate limits, secret handling, backups and logging where required
- Privacy notice, consent controls and minimal analytics
- CI, preview deployments, rollback path, error monitoring and support ownership

## Recommended tool stack

| Need | Recommended tools | Why |
|---|---|---|
| Design/prototyping | Figma; Penpot (open source) | Flows, layouts, design tokens, components and handoff |
| Frontend implementation | Existing framework; React/Next.js when suitable; UDI React package | Avoid unnecessary rewrites; reuse tested primitives |
| Code editor | VS Code, Cursor or another IDE | Local source control and debugging |
| AI coding | Codex, Claude Code, Cursor or Gemini CLI | Repository-aware implementation and test iteration |
| Component documentation | Storybook | Isolate and document component states |
| Browser testing | Playwright | Repeatable browser-level user journeys |
| Accessibility | axe-core, W3C WAI guidance, keyboard and screen-reader testing | Automated checks plus human verification |
| Performance | Lighthouse, Chrome DevTools, web.dev guidance | Lab diagnostics; validate field data after release |
| Web standards | MDN, W3C HTML/CSS/WCAG, ARIA APG | Primary implementation references |
| Version control | Git + GitHub | History, review, issues and CI |
| Deployment | Vercel, Cloudflare Pages, Netlify or self-hosting | Choose based on framework, cost, data and operational needs |
| Backend | Supabase, PostgreSQL or an appropriate existing service | Auth, data and storage; enforce policies and test isolation |
| Content/media | DaVinci Resolve, Kdenlive, Audacity, OBS and caption/transcription tools | Editing, recording and accessible media production |

## Website references and learning resources

### Standards and implementation
- [W3C Web Accessibility Initiative](https://www.w3.org/WAI/) — accessibility standards and tutorials.
- [WCAG 2.2 overview](https://www.w3.org/WAI/standards-guidelines/wcag/) — current WCAG 2 guidance and conformance model.
- [WAI design and development resources](https://www.w3.org/WAI/design-develop/) — writing, design, development and component patterns.
- [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) — accessible interaction patterns.
- [MDN Web Docs](https://developer.mozilla.org/) — HTML, CSS, JavaScript and browser APIs.
- [web.dev](https://web.dev/) — performance, UX and modern web guidance.
- [Google Search Central](https://developers.google.com/search/docs) — crawlability, indexing and structured data guidance.

### Design systems and visual craft
- [Figma Learn](https://help.figma.com/) — design workflows and design-system guidance.
- [Penpot](https://penpot.app/) — open-source design and prototyping platform.
- [Storybook](https://storybook.js.org/docs) — component development and documentation.
- [Refactoring UI](https://www.refactoringui.com/) — practical visual hierarchy and interface craft.
- [Material Design](https://m3.material.io/) — interaction and component guidance; adapt, do not copy blindly.
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) — platform-specific design guidance.

### Testing and quality
- [Playwright documentation](https://playwright.dev/docs/intro) — browser automation and end-to-end tests.
- [axe-core](https://github.com/dequelabs/axe-core) — automated accessibility testing engine.
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) — performance, accessibility and best-practice diagnostics.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — application security verification requirements.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — practical secure implementation references.

### AI build and design documentation
- [Figma AI and Figma Make](https://help.figma.com/hc/en-us/articles/23870272542231-Get-started-with-Figma-AI)
- [Figma Make setup and publishing](https://help.figma.com/hc/en-us/articles/31304485164695-Create-a-Figma-Make-file)
- [v0 documentation](https://v0.dev/docs)
- [Cursor guides](https://cursor.com/guides)
- [Claude Code documentation](https://code.claude.com/docs/en/overview)
- [OpenAI Codex CLI](https://github.com/openai/codex)
- [Gemini CLI documentation](https://github.com/google-gemini/gemini-cli)

## How to use UDI with an AI agent

1. Clone the repository and read `AGENTS.md`.
2. Give the agent the project brief, target audience, stack and constraints.
3. Ask it to inspect the current code before proposing edits.
4. Ask for a plan and acceptance criteria before implementation.
5. Require small commits or checkpoints, tests, browser verification and a clear handoff.
6. Review the diff, run the commands and confirm the result yourself.

### Reusable project prompt

```text
Use the Universal Design Intelligence (UDI) repository as the quality and delivery framework.

First inspect this project and its current Git state. Read AGENTS.md, the UDI operating model, quality gates and the relevant playbook. Do not overwrite working configuration or unrelated files.

Product:
Target users:
Primary user problem:
Primary task:
Success metric:
Required pages/workflows:
Existing stack and constraints:
Reference websites/designs:
Data sources and trust boundaries:
Accessibility target: WCAG 2.2 AA
Performance and device constraints:
Deployment target:

Before coding:
1. Summarize the user journey and page inventory.
2. Identify missing information and state reasonable assumptions.
3. Propose a distinctive visual direction and component system.
4. Define acceptance criteria and tests.

Then implement the smallest complete end-to-end workflow. Use real behavior, not dead controls or fake data. Verify typecheck, lint, tests, responsive layouts, accessibility scans and production build. Inspect the rendered pages. Report exact results, remaining gaps and changed files. Do not claim unmeasured outcomes.
```

## UDI adoption and contribution

- Start with [the root README](../README.md), [agent entry point](../AGENTS.md) and [quality gates](QUALITY-GATES.md).
- Use the starter as a reference implementation; do not assume every product should look like the UDI demo.
- Keep project-specific decisions in the consuming repository.
- Report bugs with reproduction steps, expected/actual behavior, environment and screenshots where safe.
- Submit focused pull requests with tests and documentation.
- Do not upload copyrighted source books, secrets, user data or private research extracts into public issues or pull requests.

## Important limits

- AI tools can generate incorrect code, stale advice, inaccessible interactions and insecure defaults.
- Automated axe scans do not establish full WCAG conformance. Include keyboard, screen-reader, zoom and user testing.
- Lighthouse lab scores do not prove field performance.
- A visually complete page does not prove its backend workflow works.
- Tool prices, plans, quotas and features change; check official product pages before selecting.
