# UDI Project Scope and Implementation Audit — 2026-12-06

## Verdict

The underlying idea is useful, but the old framing as a “design library” undersells the desired outcome, while the repository's breadth risks turning it into a collection of unrelated assets. The revised product is a **private Project Design Intelligence Workbench**: brief → relevant evidence → decisions → artifact-specific production/implementation → verification → learning. The library remains the knowledge/evidence layer.

## Scope audit

| Area | Finding | Decision |
|---|---|---|
| 24-book corpus and 311 syntheses | Valuable evidence base, but source/claim verification is still very incomplete | Keep private; stop corpus expansion; prioritize review quality |
| Local SQLite + Python CLI | Correct local-first base; bounded source-located retrieval | Keep as core; improve ranking and test relevance |
| Artifact routing | Existing router has creative playbooks, but the prompt previously forced every task into a generic UX spec | Fixed in this revision with distinct and combinable software, media, presentation, brand and graphic workflows |
| MCP adapter | Read-only stdio boundary is appropriate | Keep optional; no network server or write tools by default |
| React package / Next.js / Remotion | Useful examples, but not the central product | Freeze feature expansion; maintain only against actual owner use |
| Templates / playbooks | Broad coverage, risk of duplication and low-signal maintenance | Retain curated playbooks; templates remain optional; add no new domain without demonstrated demand |
| Showcase and intro reel | Useful demonstration/communication assets, not core acceptance | Keep; do not confuse polish with validated utility |
| SaaS/backend/mobile/JARVIS | No evidence these are required for the personal workflow | Explicitly exclude |

## Confirmed repository facts

- Git checkout was clean on `main` at audit start; source books, EPUBs, extracted text, SQLite and owner preferences are not tracked.
- 24 local source works; 2,445,549 extracted words; 11,288 indexed passages; latest `audit_source_corpus.py` run reports 271 chapter locators, no missing source files and SQLite integrity OK.
- 311 synthesis manifest rows across 24 works. These are not equivalent to chapter locator count.
- At audit time, source-text review had 3 `text_checked`, figure review had 2 `visually_checked`, and claim review had 0 reviewed rows. The manifest is the live source of truth; recheck after every source-review commit.
- Private corpus, SQLite and owner profile are excluded from Git. The tracked React `dist/` output and test snapshots are intentional package/CI artefacts; do not delete without checking package exports and visual test dependencies.
- The working tree contains large ignored local dependencies/build outputs. Do not run broad cleanup or remove active build output as a supposed repository optimization.

## Implementation defect fixed

`udi_design.py` previously described all `design` requests as complete UX/UI specifications and its base prompt always emphasized screens/components. A reel + pitch-deck request therefore received a software-centric deliverable even though the creative playbooks were retrieved. The router now produces artifact-specific production guidance for software, video/media, presentations, brand identity and static graphic work; it supports combined requests and matches terms at word boundaries (preventing `ui` from matching inside unrelated words such as “build”). Regression tests cover these cases.

## Architectural recommendation

1. **Evidence layer:** private sources, source register, locator/review manifest, concise original synthesis, current official references.
2. **Retrieval layer:** local FTS search, topic routing, artifact classification, bounded evidence pack with provenance.
3. **Decision layer:** task brief, assumptions, options/trade-offs, selected decision and rationale.
4. **Execution layer:** owner-selected AI/design/dev/creative tools; no forced framework or provider.
5. **Verification layer:** task acceptance criteria, tests/visual inspection/rights/accessibility checks as appropriate, outcome record.
6. **Learning layer:** retain only reviewed reusable lessons; do not generalize from one project or an unverified model output.

## Priority order

- **P0:** finish source/claim review and resolve evidence/provenance exceptions; preserve privacy and corpus integrity.
- **P1:** test artifact routing/retrieval relevance on real owner tasks across software, brand, video and presentations; record false positives/omissions.
- **P2:** add a compact project decision/evaluation record and feedback loop; avoid duplicate documentation and backlogs.
- **P3:** improve optional MCP ergonomics and context-pack export only where repeated use proves friction.
- **Deferred:** expand React components, starter apps, public deployment, hosted backend, authentication, mobile app and JARVIS integration.

## Acceptance criteria for the revised idea

- Every task is classified into one or more correct artifact workflows.
- Evidence packs are relevant, bounded and source-located; irrelevant source domains are not injected by default.
- Context packs separate source evidence, current official guidance, assumptions and project decisions.
- Outputs include acceptance criteria and verification steps appropriate to the artifact.
- Real project outcomes can be recorded without publishing private project data.
- Private books, extracted corpus, SQLite and owner profile remain local.

## Limitations

This is a repository/documentation/code inspection plus a local corpus integrity run and targeted CLI behavior test. It is not a chapter-by-chapter review of all books, full UX study, formal legal opinion, human participant test or a proof that all 311 syntheses are correct. The latest GitHub Actions run for the new revision must pass before CI is reported green.
