# UDI Canonical Remaining-Work Register

**Scope:** personal, knowledge-first design and creative library. This is the single authoritative backlog. It excludes a mobile app, SaaS backend, authentication, JARVIS integration and public product launch.

Last reconciled: 2026-12-07.

**Review-state distinction:** the manifest records human review states. Assistant-assisted source comparisons and selected figure inspections are documented in the synthesis notes and validation reports; they are not owner/editor acceptance and do not automatically change manifest states.

## Core acceptance — owner/private-corpus evidence required

| ID | Work | Evidence required | Status |
|---|---|---|---|
| CORE-01 | Review all 311 synthesis drafts against original source passages | Per-entry human source-text review, reviewer, date, confidence and exception in the review manifest; confirm locator precision where grouped TOC entries cover multiple subtopics; the Grid Systems photography and illustration TOC locators have now been image-verified; source-passage and claim-level review remain open | Open — 8 source-text entries text_checked and 303 not_started; 7 figure entries visually_checked and 304 not_started; all 311 claim reviews not_started. Assistant-assisted full-chapter text comparisons are separately recorded for About Face (21 chapters) and A Web for Everyone (12 chapters). Selected figure inspections are documented in separate reports for both books. These do not change human review states. |
| CORE-02 | Verify OCR-derived Don Norman headings and page mapping | Seven chapter-opener images compared; PDF physical and printed-page locators recorded in the synthesis note and generated locator register | Assistant image comparison complete — human editorial review of synthesis claims remains in CORE-01/CORE-07; no claim-level review is implied |
| CORE-03 | Inspect diagrams/examples in Grid Systems in Graphic Design and Making and Breaking the Grid | Representative scan pages and EPUB image assets sampled across practical layouts, identity, 3D/exhibition systems, grid-based examples and expressive grid-breaking; all 17 major-section EPUB spine file locators now recorded; dated evidence tables added to both synthesis notes | Partially complete — expanded purposive sample now covers 18 unique EPUB pages across grid diagrams, print/editorial, web/mobile, identity, colour fields, expressive typography and alternative axes; remaining figures and full human editorial review remain open |
| CORE-04 | Verify flagged physical-page candidates in PDFs | All flagged candidates resolved: A Web for Everyone, Learning React and Inclusive Design chapter openers checked (12/12 each); Observing the User Experience (19/19); The Elements of Typographic Style (11/11); Nudge Chapter 8 heading checked; false TOC/code-example/running-header/interior-page matches removed | Complete for the flagged candidate set on 2026-12-06; this does not imply every page in every source has been visually audited |
| CORE-05 | Complete owner acceptance tests UDI-01 through UDI-05 | Actual test results and owner sign-off in OWNER-ACCEPTANCE-TEST.md | Open — not run by owner |
| CORE-06 | Resolve exact supplied-file revision/printing for Refactoring UI and The Mom Test, or retain an explicit provenance exception | SUPPLIED-SOURCE-PROVENANCE-EXCEPTIONS.md records available metadata, limitations and the private local SHA-256 manifest | Provenance exception documented — exact revisions remain unresolved; retain both syntheses as provisional until owner supplies/confirms authoritative edition evidence |
| CORE-07 | Editorially review high-priority claims | Attribution, locator precision, claim type, applicability, counterexamples, currentness, rights-safe paraphrase and acceptance criteria | Open — twelve assistant-assisted claim-review pilots completed (Refactoring UI color systems; A Web for Everyone Chapters 5, 7–12; About Face Chapters 15, 16, 18 and 21). A separate cross-chapter consistency consolidation now reconciles the 12 A Web for Everyone chapter syntheses and seven selected-claim reviews into an integrated framework; this is not a thirteenth claim-review pilot. Exact Refactoring UI PDF revision and human editorial acceptance remain open |
| CORE-08 | Re-run the local corpus integrity audit after corpus changes | Dated audit_source_corpus.py output; latest audit on 2026-12-06 passed | Maintenance gate — latest run passed |

## Applied validation — real project evidence retrieval

| ID | Work | Evidence | Status |
|---|---|---|---|
| APPLIED-01 | Validate task-specific UDI retrieval against a real owner project before claiming design-outcome improvement | `docs/validation/APPLIED-UDI-PILOT-PROCUREPROOF-EVIDENCE-PASSPORT-2026-12-07.md` — ProcureProof supplier evidence passport; 12 initial private-book excerpts manually screened, focused retrieval probes, source-locator checks and static implementation inspection | **Three-project retrieval pilot + broad-baseline comparison completed**. Reconstructed broad non-strict baseline: 0/32 gold-relevant passages across ProcureProof, JanaSetu AI and CrewForge. Strict task-matched retrieval: 6/6 manually judged gold pairs (2/2 per task; 4 unique source/locator pairs). The baseline is a reconstructed broad route, not a frozen pre-change checkout; the private gold sets are small and non-exhaustive. Added local evaluation script, private gold set and regression tests. Project/user outcome improvement remains unmeasured. Completed paired design-decision trial against exact committed baseline `4a76318`: baseline 0/2 vs strict UDI 2/2 selected gold passages for ProcureProof; status/label recommendation is more directly evidence-supported. Same assistant reviewed both conditions; no blind scoring, implementation or user outcome was measured. Trial: `docs/validation/PAIRED-DESIGN-DECISION-TRIAL-PROCUREPROOF-2026-12-07.md`. Next: independent human review, then test the status model in a second project/task before making causal or outcome claims. |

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
| REPO-09 | Make source-corpus audit output non-destructive to curated locator metadata | `audit_source_corpus.py` defaults to `research/generated/SOURCE-CORPUS-AUDIT.md` and refuses an explicit output path equal to the curated locator register; three regression tests verify separation and byte-for-byte preservation | Complete locally — 3 focused tests and 97-test full suite pass; actual 24-source audit passed and curated register SHA-256 was identical before/after |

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


### CORE-07 claim review pilot 9 — A Web for Everyone, Chapter 9 accessible media (2026-12-07)

- Compared seven selected claim areas against the supplied PDF: redundant sensory cues (printed pp. 152–154), context-sensitive alt text and decorative/functional images (pp. 154–157), complex-image explanations (p. 158), captions/audio description/transcripts (pp. 157–163), caption quality and ASR (pp. 160–162), and dynamic media/sign-language interpretation (pp. 164–166). Chapter opener: PDF physical p. 168 / printed p. 149; reviewed content locators map printed pp. 151–166 to PDF physical pp. 170–185.
- Cross-checked current WCAG 2.2 SC 1.1.1, 1.2.1–1.2.6, 1.3.3, 1.4.1–1.4.2, 2.2.2 and 2.3.1. Distinguished captions from dialogue-only subtitles and transcripts; corrected conformance levels (prerecorded captions A, live captions AA, prerecorded audio description AA, sign language AAA). Qualified blanket autoplay advice against the actual SC thresholds and exceptions.
- Added `docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-ACCESSIBLE-MEDIA-2026-12-07.md` with seven claim decisions, exact source locators, current-standard mapping, testable acceptance criteria and evidence limitations. Updated Chapter 9 synthesis.
- This is assistant-assisted selected-claim review only. No actual media/player, caption file, screen reader, keyboard workflow, flash-analysis tool or representative user was tested; no full figure audit or human editorial acceptance was performed. Manifest human claim-review states remain `not_started`.


### CORE-07 claim review pilot 10 — A Web for Everyone, Chapter 10 universal usability (2026-12-07)

- Compared seven selected claim areas against the supplied PDF, printed pp. 176–187 (PDF physical pp. 193–204), with chapter context at printed pp. 175–192 (physical pp. 192–209): safe exploration/reversibility; direct manipulation/nonvisual feedback; progressive disclosure; rewards/status; novice/expert support; layered content/task guidance; and inclusive usability research/testing.
- Cross-checked WCAG 2.2 SC 1.3.2, 2.1.1, 2.4.3, 2.5.1–2.5.2, 2.5.7, 3.2.6, 3.3.4, 4.1.2 and 4.1.3. Clarified that progressive disclosure and undo are not standalone WCAG requirements; SC 3.3.4 applies to specified legal/financial/data submissions; ordinary disclosure state changes are not automatically SC 4.1.3 status messages; and gamification is not universally beneficial.
- Added `docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-UNIVERSAL-USABILITY-2026-12-07.md` with seven decisions, exact source locators, current-standard mapping, acceptance checks and limitations. Updated Chapter 10 synthesis.
- Strengthened the distinction between conformance and usability: W3C recommends usability testing with people with disabilities in addition to functional conformance testing. No product, prototype, assistive-technology workflow or participant session was tested in this review; no full figure audit or human editorial acceptance was performed. Manifest human claim-review states remain `not_started`.


### CORE-07 claim review pilot 11 — A Web for Everyone, Chapter 11 integrated process (2026-12-07)

- Compared seven selected claim areas against the supplied PDF, printed pp. 193–205 (PDF physical pp. 212–224), with chapter context printed pp. 192–207 (physical pp. 210–226; the opener is unnumbered): organizational commitment/accountability; baseline and resource assessment; policy/training/decision rights; authoring tools; style guides/media libraries; procurement; and inclusive mixed-method evaluation/maintenance. Chapter opener: PDF physical p. 210, image-checked in the locator register.
- Cross-checked W3C WAI organizational lifecycle, policy and implementation guidance; ATAG 2.0 and its Part A/Part B distinction; WCAG-EM 2.0 (July 2026); WCAG 2.2 overview; evaluation-tool limitations; and disabled-user evaluation. Clarified that governance guidance is not normative WCAG conformance, ATAG concerns both authoring-tool UI and accessible output support, WCAG-EM is a methodology rather than certification, and automation/user studies cannot replace one another or guarantee universal accessibility.
- Added `docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-INTEGRATED-PROCESS-2026-12-07.md` with seven decisions, exact source locators, standards/guidance mapping, acceptance checks and limitations. Updated Chapter 11 synthesis.
- Qualified 2014 BS 8878 and procurement examples as historical/jurisdiction-specific; no current legal applicability was inferred. No organization, vendor, tool, product, assistive-technology workflow or participant study was tested. Human editorial acceptance remains open; manifest human claim-review states remain `not_started`.


### CORE-07 claim review pilot 12 — A Web for Everyone, Chapter 12 future/design for all (2026-12-07)

- Compared seven selected claim areas against the supplied PDF, complete chapter body physical pp. 229–236 (printed pp. 210–217), plus opener physical p. 228 (image-checked in the locator register): flexible interaction/presentation; mainstream accessibility infrastructure; accessibility embedded in ordinary work; disabled-person participation and education; mainstream features versus specialist assistive technology; low-friction/invisible accessibility; and accessible release expectations.
- Cross-checked current W3C WCAG 2.2, WCAG 2 Overview, WCAG 3 Introduction and September 2026 Working Draft status, and WCAG2ICT guidance. Clarified that WCAG 2.2 remains the current stable web-content standard; WCAG 3 remains incomplete and subject to change; WCAG2ICT is informative guidance for non-web ICT and not complete coverage; and mainstream platform features do not replace application-level testing or specialist assistive technology.
- Qualified “don’t launch until it’s accessible” as a scoped release principle: block known critical access barriers, define conformance target and representative scope, verify fixes and document residual risk. Rejected literal claims of provable universal usability. Added `docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-FUTURE-DESIGN-FOR-ALL-2026-12-07.md` with seven decisions, source locators, standards mapping, acceptance checks and limitations. Updated Chapter 12 synthesis.
- Historical device, browser, voice-assistant and platform examples are not treated as evidence of current capability. No product, platform, AT workflow, participant session, release gate or conformance audit was tested. Human editorial acceptance remains open; manifest human claim-review states remain `not_started`.


### CORE-07 cross-chapter consolidation — A Web for Everyone (2026-12-07)

- Reconciled all 12 chapter-level syntheses and seven selected-claim reviews (Chapters 5 and 7–12) into `docs/validation/CROSS-CHAPTER-CONSISTENCY-A-WEB-FOR-EVERYONE-2026-12-07.md`.
- Added a crosswalk distinguishing normative WCAG criteria, informative W3C guidance, ATAG authoring-tool requirements, evaluation methodology, practitioner heuristics and governance. Resolved tensions around defaults/customization, universal design/individual variation, invisible/discoverable accessibility, progressive disclosure/status messages, reversibility/authorization, plain language/precision, media alternatives and conformance/usability.
- Updated the book synthesis with ten actionable UDI rules. This consolidation does not increment the selected-claim pilot count.
- No product, code, assistive-technology workflow, participant study or release gate was tested. Human editorial acceptance remains open; manifest human review states remain `not_started`.


### CORE-07 cross-book consistency consolidation — unified UDI design framework (2026-12-07)

- Compared the 21-chapter *About Face* synthesis, all 12 *A Web for Everyone* chapter syntheses and seven selected-claim reports, four selected *About Face* claim reviews, the targeted *Refactoring UI* color review, and relevant source notes across research, content, interaction, visual craft, inclusion, behavior and engineering.
- Added `docs/validation/CROSS-BOOK-CONSISTENCY-UNIFIED-UDI-DESIGN-FRAMEWORK-2026-12-07.md` with a domain crosswalk, confirmed alignments, resolved tensions, a 12-step workflow, decision hierarchy and evidence model. Updated `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md` with integrated cross-book decision rules while preserving P01–P31.
- Key resolutions: goals/personas must not erase diversity; efficiency must not remove comprehension or safeguards; conventions can be departed from only with evidence; direct manipulation needs equivalent paths; undo is risk-dependent; visual craft is subordinate to accessibility and content; defaults must preserve autonomy; prototypes do not prove production behavior.
- This is assistant-assisted consolidation, not a new claim-review pilot or exhaustive review of every source passage. No product, codebase, user study, assistive-technology workflow or production system was tested. Human editorial acceptance remains open; manifest human-review states remain `not_started`.
