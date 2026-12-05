# AI Tool Adapters — Personal UDI Workflow

UDI is the canonical design and engineering context. Do not maintain separate, conflicting design standards for each AI tool. Each adapter should load the same brief, design-engine rules, relevant playbook, evidence excerpts and acceptance criteria.

## Universal context pack

Generate a task-specific pack on the laptop:

```bash
cd ~/.config/udi
python3 scripts/udi_design.py design "Describe the product and UX task" --project /path/to/project --platform web --output /tmp/udi-context.md
```

Other modes: `audit`, `implement`, `critique`, `research`. Design/audit/implementation packs include a balanced core across interaction, visual craft, accessibility, research, content and frontend, plus task-relevant domains. The generator retrieves relevant short passages from the private local corpus and automatically includes `local/OWNER-DESIGN-PREFERENCES.md` when present. It uses `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md` as the working rule catalogue and keeps book selection task-specific rather than stuffing all 24 sources into every prompt. Use `--no-profile` to omit that local profile. Attach or paste `/tmp/udi-context.md` into the AI session after reviewing it for private details. A remote model cannot read the local database unless its excerpts are explicitly supplied.

## Private book retrieval

The local corpus has 24 sources (19 PDFs, 5 EPUBs). PDF passages use extracted page indices; EPUB passages use spine-section locators, with a generated index at `local/EPUB-SECTION-INDEX.md`. Search one source or broaden terms:

```bash
python3 scripts/search_knowledge.py "keyboard focus" --source A_Web_for_Everyone --limit 8
python3 scripts/search_knowledge.py "contrast color focus" --any --limit 12
python3 scripts/udi_design.py research "visual hierarchy typography" --limit 12
```

The working operational synthesis is `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md`. It includes original actionable rules, source locators, application guidance, verification methods and a coverage matrix across all 24 books. It is a first synthesis, not exhaustive chapter-by-chapter review.

## Tool handoff contracts

### ChatGPT
Provide the context pack, project brief and relevant screenshots/files. Ask for a structured UX/product plan, evidence-based alternatives, implementation plan and test matrix. Use Work or connected coding workflows only with explicit project/account permissions. Do not claim a repo was changed unless the tool actually changed it.

### Codex / Claude Code / Gemini CLI / Cursor / GitHub Copilot
Use repository instruction files as the entry point. Require repository inspection, Git-state review, a proposed plan, reversible changes, small implementation steps, browser verification and test results. Keep the local book corpus available on the machine; supply relevant excerpts in remote/cloud sessions only after checking data handling and authorization.

### Figma AI / Figma Make / Penpot
Give the tool: audience, primary task, platform, information architecture, visual thesis, semantic tokens, responsive rules, component/state inventory, content examples, accessibility constraints and explicit anti-goals. Request editable components and variants, not a single flattened mockup. Ask for desktop and mobile states, realistic content, empty/error/loading states and interaction prototypes. Inspect constraints, auto layout, variables, component properties, text styles and accessibility manually. Use the generated W3C DTCG token sets under packages/tokens/figma-export/ and follow docs/FIGMA-TOKEN-WORKFLOW.md; round-trip imports are reviewed, not auto-applied.

### Antigravity and browser-based AI agents
Use the generated context pack as the first instruction, then provide the repository path, exact files or an authorized workspace connection. Ask the agent to inspect the existing project and report its findings before edits. Do not assume it automatically reads `AGENTS.md` or can query the private local SQLite corpus; verify those capabilities in the actual session. If it cannot access local files, attach the relevant source excerpts, screenshots and design brief manually. Require a diff, test output and browser evidence.

### Gemini in Brave / browser chat
A browser chat generally does not inherit the laptop's local filesystem or private research database. Paste `/tmp/udi-context.md`, attach only the relevant files/screenshots, and ask for a structured design critique or implementation plan. Use a local coding agent for direct repo edits, or manually apply and test the recommendations. Check privacy settings before uploading proprietary screenshots or source code.

### Gemini in Android Studio
Provide the mobile task, device/API range, Compose or Views architecture, navigation model, Material 3 or existing design-system rules, dynamic type, touch behavior, accessibility semantics, dark theme and offline/error states. Ask for native interaction patterns rather than a web page squeezed into a phone. Verify with emulator and physical-device checks, TalkBack, font/display scaling, keyboard where relevant and current Android developer documentation.

### v0 / prompt-to-UI generators
Give the generator the exact route/screen, user task, existing stack, data shape, visual thesis, tokens, component contracts and required states. Ask it to avoid invented backend functionality. Import generated code into the real repository, then inspect dependencies, semantics, responsive behavior, security and tests. Treat generated code as a draft.

### Image-generation tools
Use only for assets that need to be images: illustration, photography direction, textures, icons where appropriate, storyboards or visual concept exploration. Specify subject, composition, art direction, palette, aspect ratio, background, intended placement and licensing/rights constraints. Do not use raster images as substitutes for editable UI, diagrams with exact data, or functional prototypes.

## Real-browser audit

From the target project directory, where `@playwright/test` and `@axe-core/playwright` are installed (add them as development dependencies and install Chromium if that project does not already use Playwright):

```bash
node ~/.config/udi/scripts/udi_browser_audit.mjs \
  --url http://localhost:3000/ \
  --url http://localhost:3000/components \
  --viewport 320x800,390x844,768x1024,1440x900 \
  --out ./artifacts/udi-audit
```

The audit captures screenshots and a JSON report with DOM structure, accessible-name/label heuristics, document overflow, browser errors and axe violations. Run it on authenticated/role-specific routes only in an authorized local or test environment. Use seeded/test data only: screenshots can expose personal or proprietary information, so keep audit artifacts local and do not upload them to AI tools without approval. It does not test user comprehension, task success, every keyboard path or full WCAG conformance.

## Standard design handoff payload

```text
PROJECT + EXISTING STACK:
AUDIENCE + CONTEXT:
PRIMARY USER TASK:
EVIDENCE / ASSUMPTIONS:
PLATFORM + VIEWPORTS + INPUT MODES:
LANGUAGES + ACCESSIBILITY NEEDS:
INFORMATION ARCHITECTURE:
VISUAL THESIS + BRAND PERSONALITY:
TOKENS + COMPONENTS:
SCREEN / STATE INVENTORY:
REAL CONTENT / DATA SHAPES:
RESPONSIVE RULES:
ANTI-GOALS:
ACCEPTANCE CRITERIA:
TESTS + VERIFICATION:
OPEN RISKS:
```

## Agent quality contract

- Never fabricate users, data, sources, integrations or metrics.
- Do not copy competitor interfaces without understanding the underlying pattern and rights.
- Avoid generic AI-looking defaults; visual choices must serve the product and audience.
- Do not output only a screenshot when working source/components are required.
- Do not call an interface complete until important interactions and states work.
- Preserve existing project code and explain changes.
- Test the actual output and report limitations.
