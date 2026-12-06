# UDI Repository Cleanup and Optimization Audit — 2026-12-06

## Scope and result

Audited the local Fedora checkout at /home/psp/projects/Universal-Design-Intelligence, the tracked Git tree, local corpus boundaries, build environments, quality workflows and repository navigation.

- Tracked files after this cleanup: 306.
- Tracked Markdown files after this cleanup: 132.
- Private local source works: 24 (19 PDFs, 5 EPUBs); none are tracked.
- Private local extracted corpus: approximately 51 MB; ignored by Git.
- Private local SQLite index: approximately 47 MB; ignored by Git.
- Owner-specific local context: retained under ignored local/.
- Repository-relative Markdown links and heading anchors: 188 checked across 145 Markdown files, zero errors.
- Tracked empty files: zero.
- Tracked exact duplicate contents: one pair, both intentional CSS declaration entry points (styles-css.ts and tokens-css.ts, each emits a distinct declaration path). Neither was deleted because package exports depend on both.
- Tracked case-only path collisions: zero.
- Tracked sensitive-file scan: no private book, database, private key or real environment file found; .env.example is intentional.
- Latest corpus audit: 24 sources, 2,445,549 words, 11,288 passages, 264 chapter locators, zero missing sources, SQLite integrity OK.
- Latest GitHub Actions run: all four jobs passed (run 47638481373).

## Safe cleanup applied

- Replaced the 46-item duplicated roadmap checkbox backlog with a concise 72-line roadmap and one canonical remaining-work register.
- Corrected stale verification counts and separated core library acceptance from optional UI/device, deployment, Figma and AI benchmark work.
- Added a repository-wide Markdown link/anchor checker and wired it into CI.
- Added ignore rules for Python test/tool caches and generic local cache directories; removed .pytest_cache and project-owned Python bytecode caches.
- Kept the historical build log as implementation evidence rather than deleting it.

## Protected local assets intentionally retained

| Path/data | Approximate size | Reason |
|---|---:|---|
| Root PDF/EPUB source works | 24 files | Private research source corpus; needed for page/figure review |
| research/extracted/ | 51 MB | Searchable local source extraction |
| research/udi-knowledge.sqlite3 | 47 MB | Local FTS5 index used by retrieval |
| local/ | 16 KB | Owner-specific preferences and local indexes; private |
| .venv-udi-mcp/ | 62 MB | Working optional MCP test environment; pip check passed |
| .pnpm-store/ | 483 MB | Local package-manager cache; preserves faster/offline dependency installation |
| Package node_modules trees | ~1.2 GB | Installed dependencies for React, Next.js and Remotion; deleting would force reinstall |
| templates/software-nextjs/.next/ | 143 MB | Retained because a Next.js server process was active during the audit; deleting could disrupt the running local app |
| packages/react/dist/ | 584 KB | Generated local package output consumed by the Next.js starter |
| Showcase screenshots and intro reel | tracked | Intentional visual regression and communication artifacts |

No broad git clean, recursive node_modules deletion, package-store pruning, source corpus deletion or process termination was performed.

## Remaining optimization opportunities

- The local checkout is large because three independent JS projects have installed dependency trees and a package store. This is an environment footprint, not tracked repository bloat. Reclaiming it requires removing/reinstalling dependencies and may disrupt offline work; it was deliberately not done.
- The Next.js .next output can be regenerated, but an active next start process was detected. Remove it only after stopping that app normally.
- The full official-source register needs a broader dated refresh beyond the targeted W3C/WCAG review.
- The private source review and owner acceptance tasks remain open; cleanup does not change those evidence requirements.

## Final cleanup boundary

The public Git repository is clean of private book files, extracted source text, SQLite data, local preferences and real secrets. No unreferenced tracked file was deleted merely because its name or contents looked repetitive. All retained generated/local data has an identified purpose above.
