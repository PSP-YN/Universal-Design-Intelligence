# UDI Canonical Remaining-Work Register

**Scope:** personal, knowledge-first design and creative library. This is the single authoritative backlog. It excludes a mobile app, SaaS backend, authentication, JARVIS integration and public product launch.

Last reconciled: 2026-12-06.

## Core acceptance — owner/private-corpus evidence required

| ID | Work | Evidence required | Status |
|---|---|---|---|
| CORE-01 | Review all 311 synthesis drafts against original source passages | Per-entry source-text review, reviewer, date, confidence and exception in the review manifest; confirm locator precision where grouped TOC entries cover multiple subtopics; one Grid Systems entry remains only partially paginated at subtopic level | Open — 3 source-text entries text_checked and 308 not_started; 2 figure entries visually_checked and 309 not_started; all 311 claim reviews not_started |
| CORE-02 | Verify OCR-derived Don Norman headings and page mapping | Seven chapter-opener images compared; PDF physical and printed-page locators recorded in the synthesis note and generated locator register | Assistant image comparison complete — human editorial review of synthesis claims remains in CORE-01/CORE-07; no claim-level review is implied |
| CORE-03 | Inspect diagrams/examples in Grid Systems in Graphic Design and Making and Breaking the Grid | Representative scan pages and EPUB image assets sampled across practical layouts, identity, 3D/exhibition systems, grid-based examples and expressive grid-breaking; all 17 major-section EPUB spine file locators now recorded; dated evidence tables added to both synthesis notes | Partially complete — representative sample inspected; uninspected figures and full human editorial review remain open |
| CORE-04 | Verify flagged physical-page candidates in PDFs | All flagged candidates resolved: A Web for Everyone, Learning React and Inclusive Design chapter openers checked (12/12 each); Observing the User Experience (19/19); The Elements of Typographic Style (11/11); Nudge Chapter 8 heading checked; false TOC/code-example/running-header/interior-page matches removed | Complete for the flagged candidate set on 2026-12-06; this does not imply every page in every source has been visually audited |
| CORE-05 | Complete owner acceptance tests UDI-01 through UDI-05 | Actual test results and owner sign-off in OWNER-ACCEPTANCE-TEST.md | Open — not run by owner |
| CORE-06 | Resolve exact supplied-file revision/printing for Refactoring UI and The Mom Test, or retain an explicit provenance exception | SUPPLIED-SOURCE-PROVENANCE-EXCEPTIONS.md records available metadata, limitations and the private local SHA-256 manifest | Provenance exception documented — exact revisions remain unresolved; retain both syntheses as provisional until owner supplies/confirms authoritative edition evidence |
| CORE-07 | Editorially review high-priority claims | Attribution, locator precision, claim type, applicability, counterexamples, currentness, rights-safe paraphrase and acceptance criteria | Open — partial notes exist; full review not evidenced |
| CORE-08 | Re-run the local corpus integrity audit after corpus changes | Dated audit_source_corpus.py output; latest audit on 2026-12-06 passed | Maintenance gate — latest run passed |

## Repository implementation — completed

| ID | Work | Evidence | Status |
|---|---|---|---|
| REPO-01 | Add seven creative-domain playbooks and route matching tasks to them | Seven playbooks; seven routing regression tests and seven generated-context checks | Complete |
| REPO-02 | Define per-entry evidence review metadata and generate the review manifest | RESEARCH-REVIEW-METADATA-SCHEMA.md; 311-row SYNTHESIS-REVIEW-MANIFEST.csv; 311 populated locators (148 PDF physical-page, 88 printed-page, 75 EPUB section; zero unknown rows; one grouped Grid Systems locator is partial); review-state preservation; manifest consistency check | Complete as tooling; source review itself remains CORE-01 |
| REPO-03 | Consolidate duplicate roadmap checklists into this canonical register | IMPLEMENTATION-ROADMAP.md links here and no longer repeats a checkbox backlog | Complete |
| REPO-04 | Validate repository-relative Markdown links and source-register references | audit_markdown_links.py; audit_library_references.py; both run in CI | Complete |
| REPO-05 | Refresh official-source register | Expanded 2026-12-06 review covers Google Search Central updates, Core Web Vitals, React, Next.js, Playwright, axe-core, MDN and reduced-motion guidance, Schema.org, YouTube Shorts, MeitY DPDP commencement notices, CC BY 4.0, U.S. Copyright Office AI reports and EBU R 128 in RESEARCH-SOURCES.md | Partially complete — Storybook documentation and browser-vendor-specific implementation/compatibility pages remain for a future project-triggered refresh |
| REPO-06 | CI-check review manifest coverage | build_research_review_manifest.py --check in CI | Complete |
| REPO-07 | Perform repository cleanup and classify local generated data | REPOSITORY-CLEANUP-AUDIT-2026-12-06.md; safe caches removed, protected local data retained | Complete |
| REPO-08 | Verify latest full quality workflow | Run 47640521441 (commit e9aa5b8) completed successfully across all four jobs; later commits have separate workflows | Prior revision verified; current HEAD still requires its own successful workflow |

## Optional tracks — deferred until justified by a concrete project

- Manual screen-reader, keyboard, zoom/reflow, touch and physical-device checks for optional interface components/starters.
- Moderated or unmoderated user testing with a defined audience, tasks, consent and evidence.
- Figma live-file Variables/Tokens Studio round-trip.
- Paired baseline/UDI trials in at least two real AI tools, with identical conditions and human-reviewed scorecards.
- Public showcase deployment, custom domain, indexing, structured data and analytics.
- Virtualized tables, backend/authentication/provider examples and package publication.
- Additional component patterns or creative playbooks driven by real project needs.

## Explicitly out of scope

- Building a phone app or requiring phone validation.
- Backend/authentication/SaaS architecture as a default.
- JARVIS integration.
- Publishing private books, extracted text, SQLite corpus or owner-only preferences.
- Guarantees of good design, conversion, virality, accessibility conformance or AI benchmark superiority.

## Exit criteria

The research library baseline is accepted only when CORE-01 through CORE-07 have evidence-based dispositions and CORE-08 remains a passing maintenance check. A blocked item may close only with a documented reason, scope limitation and accepted residual risk—not by changing its status to passed without evidence.
