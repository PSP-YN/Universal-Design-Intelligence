# Contributing to UDI

UDI is a research-backed toolkit for product design, UI/UX, frontend implementation and verification. Contributions should improve a real workflow, be testable, and preserve the project's local-first privacy boundary.

## Before you start

1. Read the [README](README.md) and [implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md).
2. Open the [documentation portal](https://github.com/PSP-YN/Universal-Design-Intelligence/tree/main/docs) or run the local Next.js starter to inspect the component lab and guides.
3. Check existing issues and discussions before starting a large feature.
4. For substantial changes, describe the user problem, proposed behavior, non-goals and acceptance criteria first.

## Development environment

- Node.js: use the version supported by the repository and its lockfile.
- Package manager: pnpm 12.18.0 (Corepack may be used where available).
- Python: Python 3.11 or newer is recommended for the scripts.
- Browsers: Playwright 1.65.2; CI uses the pinned Ubuntu 24.04 Playwright image.

```bash
git clone https://github.com/PSP-YN/Universal-Design-Intelligence.git
cd Universal-Design-Intelligence
corepack enable
corepack prepare pnpm@12.18.0 --activate
pnpm install --frozen-lockfile
pnpm --dir packages/react build
pnpm --dir templates/software-nextjs dev
```

The starter runs locally. It does not require a production database or API key for its static examples.

## Private research and data handling

The owner’s local book corpus, extracted text, SQLite FTS5 index, generated private context packs and personal design profile are not part of the public repository. Do not add them to commits, issues, pull requests, screenshots or third-party services. Keep local assets gitignored. Before publishing, inspect `git status`, `git diff --stat` and the staged file list.

## Quality checks

Run the relevant checks before opening a pull request. For broad changes, run all of them:

```bash
python3 -m unittest discover -s scripts/tests -v
python3 scripts/validate_design_tokens.py
python3 scripts/figma_tokens.py check
python3 scripts/validate_caption_layout.py templates/video/examples/vertical-caption-layout.json --preset vertical-9x16
pnpm --dir packages/react test
pnpm --dir packages/react typecheck
pnpm --dir packages/react test:consumer
pnpm --dir templates/software-nextjs typecheck
pnpm --dir templates/software-nextjs lint
pnpm --dir templates/software-nextjs exec playwright test
pnpm --dir templates/software-nextjs build
python3 scripts/udi_seo_audit.py templates/software-nextjs/.next/server/app
git diff --check
```

Visual snapshot changes require an intentional review. Do not regenerate baselines merely to make a failing test green. Automated axe and contrast checks are not a WCAG conformance claim; manual keyboard, screen-reader, zoom/reflow and real-device checks remain necessary.

## Component and interaction contributions

- Prefer semantic HTML and native browser behavior over custom ARIA widgets.
- Include keyboard behavior, focus management, accessible names and state announcements.
- Cover loading, empty, error, disabled, success and recovery states where relevant.
- Keep controlled and uncontrolled APIs predictable and document server/client ownership.
- Add SSR coverage and browser tests for meaningful behavior.
- Avoid adding dependencies for functionality that can be implemented clearly with existing platform APIs.

## Research and documentation contributions

- Cite the source and locator for source-derived claims.
- Distinguish evidence, interpretation and assumptions.
- Cross-check time-sensitive technical guidance against primary documentation.
- Never present selected book notes as exhaustive coverage.
- Update the relevant guide, README, build log and roadmap when behavior or scope changes.

## Pull request checklist

- [ ] The user problem and intended behavior are clear.
- [ ] The implementation is scoped and avoids unrelated refactors.
- [ ] Accessibility, responsive behavior and failure states are considered.
- [ ] Relevant tests pass; failures and limitations are reported honestly.
- [ ] Documentation and examples match the shipped API.
- [ ] No private corpus, generated local data, credentials or personal profile files are staged.
- [ ] The PR description includes verification evidence and known limitations.

UDI is currently an evolving 0.1.x foundation. Compatibility and APIs may change; discuss breaking changes before implementing them.
