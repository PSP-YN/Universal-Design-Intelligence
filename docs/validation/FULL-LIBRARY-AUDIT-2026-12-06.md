# UDI Canonical Remaining-Work Register

**Scope:** personal, knowledge-first design and creative library. This is the single authoritative backlog. It excludes a mobile app, SaaS backend, authentication, JARVIS integration and public product launch.

Last reconciled: 2026-12-06.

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
| CORE-07 | Editorially review high-priority claims | Attribution, locator precision, claim type, applicability, counterexamples, currentness, rights-safe paraphrase and acceptance criteria | Open — five assistant-assisted claim-review pilots completed: Refactoring UI color systems (6 claims), A Web for Everyone Chapter 5 easy interaction (5 claims), About Face Chapter 16 accessibility (7 claims), About Face Chapter 18 desktop input (6 claims), and About Face Chapter 21 controls/dialogs (7 claims), cross-checked against current W3C guidance where applicable; exact Refactoring UI PDF revision and human editorial acceptance remain open |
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


### CORE-07 claim review pilot 5 — About Face, Chapter 21 controls and dialogs (2026-12-07)

- Compared seven selected claim areas against the supplied PDF text at physical pp. 619–684 (printed pp. 589–654): control taxonomy and selection semantics; buttons versus links; bounded entry and validation; dialog scope/modality; process and notification feedback; actionable error recovery; and risk-based confirmations/reversibility.
- Cross-checked against WCAG 2.2 SC 2.1.1, 2.1.2, 2.4.3, 2.5.3, 3.3.1–3.3.4, 4.1.2 and 4.1.3, plus the WAI-ARIA APG modal-dialog pattern. Explicitly distinguished normative WCAG criteria from APG implementation guidance and web requirements from native-platform validation.
- Added `docs/validation/CLAIM-REVIEW-ABOUT-FACE-CH21-CONTROLS-DIALOGS-2026-12-07.md` with seven claim decisions, source locators, current-standard mappings, limitations and testable acceptance criteria. Updated Chapter 21 synthesis with keyboard/assistive-technology semantics, modal focus handling, programmatic status, textual error recovery and risk-based consent safeguards.
- Qualified the source's blanket “do, don't ask”/reversibility position: routine low-risk prompts may be removed where undo is robust and discoverable, but irreversible, privacy-sensitive, financial, legal and externally consequential actions still require appropriate review and authorization.
- This is assistant-assisted selected-claim review only. No implementation conformance test or human editorial acceptance was performed; manifest human claim-review states remain `not_started`.


### CORE-07 claim review pilot 6 — About Face, Chapter 15 error prevention and informing decisions (2026-12-07)

- Compared seven selected claim areas against the supplied PDF text at physical pp. 387–407 (printed pp. 357–377): rich modeless visual feedback; audible feedback; Undo and mental models; explanatory/multi-step recovery; deleted-data and version recovery; compensating correction for non-reversible external/regulated actions; and preview/compare/what-if workflows.
- Cross-checked relevant web accessibility claims against WCAG 2.2 SC 1.4.1, 1.4.2, 1.4.11, 3.3.4, 4.1.2 and 4.1.3, and checked EN 301 549 V4.1.1's corresponding non-web software requirements for colour and audio control.
- Added `docs/validation/CLAIM-REVIEW-ABOUT-FACE-CH15-ERROR-PREVENTION-2026-12-07.md` with seven decisions, exact source locators, standards mappings, limitations and testable acceptance criteria. Updated Chapter 15 synthesis.
- Rejected the source's “silence signals failure” idea as a general rule: silence is ambiguous and inaccessible as a sole signal. Optional positive audio may supplement, but never replace, visible and programmatic status. Distinguished Undo, rollback, cancellation, recall and auditable compensating correction.
- This is assistant-assisted selected-claim review only. No product implementation, assistive-technology workflow or full figure audit was tested; manifest human claim-review states remain `not_started`.

### CORE-07 claim review pilot 7 — A Web for Everyone, Chapter 7 clean presentation (2026-12-07)

- Compared six selected claim areas against the supplied PDF text at physical pp. 124–141 (printed pp. 105–122): visual hierarchy/clutter; responsive layout and reflow; user-controlled display preferences; semantic information structure; text/non-text contrast; and typography/text-spacing overrides.
- Cross-checked against WCAG 2.2 SC 1.3.1, 1.3.2, 1.3.4, 1.4.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 1.4.12 and 2.4.6. Explicitly distinguished normative success criteria from responsive-design techniques, practitioner typography advice and informative WAI Understanding documents.
- Added docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-CLEAN-PRESENTATION-2026-12-07.md with six decisions, exact source locators, current-standard mappings, limitations and testable acceptance criteria. Updated Chapter 7 synthesis with 320 CSS-pixel reflow, 200% text resizing and text-spacing override checks.
- Rejected a universal font-family prescription; clarified that WCAG 1.4.12 specifies user override values to withstand, not mandatory default typography tokens. Grayscale inspection and responsive breakpoints are heuristics/techniques, not conformance proof.
- This is assistant-assisted selected-claim review only. No product implementation, zoom/reflow workflow, assistive-technology workflow or user study was tested; manifest human claim-review states remain not_started.

### CORE-07 claim review pilot 8 — A Web for Everyone, Chapter 8 plain language (2026-12-07)

- Compared six selected claim areas against the supplied PDF text at physical pp. 146–166 (printed pp. 127–147): audience-based plain-language outcomes; audience fit without loss of technical precision; scanning and semantic structure; interface language/links/instructions; readability-formula limitations and real-content testing; and simplified summaries.
- Cross-checked against WCAG 2.2 SC 1.3.1, 1.3.2, 2.4.4, 2.4.6, 2.4.9, 3.1.1–3.1.5 and 3.3.2. Explicitly distinguished normative criteria and conformance levels from editorial heuristics; Reading Level (3.1.5), Unusual Words (3.1.3) and Abbreviations (3.1.4) are Level AAA.
- Added docs/validation/CLAIM-REVIEW-A-WEB-FOR-EVERYONE-PLAIN-LANGUAGE-2026-12-07.md with six decisions, exact source locators, current-standard mappings, limitations and testable acceptance criteria. Updated Chapter 8 synthesis.
- Corrected the source-era WCAG 2.0 mapping: Link Purpose in Context (2.4.4) is Level A, while Link Purpose Link Only (2.4.9) is AAA. Readability formulas are screening tools, not comprehension evidence; active voice and sentence length are not universal requirements.
- This is assistant-assisted selected-claim review only. No product content audit, readability measurement, assistive-technology workflow or user study was performed; manifest human claim-review states remain not_started.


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

- Consolidated all 12 chapter syntheses and the seven selected-claim reports for Chapters 5 and 7–12 into `docs/validation/CROSS-CHAPTER-CONSISTENCY-A-WEB-FOR-EVERYONE-2026-12-07.md`.
- Recorded aligned principles, resolved tensions, standards/evidence taxonomy and a ten-rule UDI accessibility framework with proposed acceptance evidence. Kept normative criteria distinct from guidance, heuristics and governance; retained WCAG 2.2 as the web-content target and treated WCAG 3/WCAG2ICT/ATAG/WCAG-EM according to their distinct status and scope.
- This is assistant-assisted consolidation, not a new claim-review pilot, product test or human acceptance. Manifest human review states remain `not_started`.


### CORE-07 cross-book consistency consolidation — unified UDI design framework (2026-12-07)

- Added `docs/validation/CROSS-BOOK-CONSISTENCY-UNIFIED-UDI-DESIGN-FRAMEWORK-2026-12-07.md`, comparing relevant research, goal-directed design, interaction, accessibility, content, visual craft, behavior and engineering sources.
- Integrated the existing P01–P31 catalogue with a 12-step UDI workflow, conflict-resolution hierarchy and evidence classification. Preserved source-specific scope and distinguished normative criteria from informative guidance, research evidence, heuristics, governance and engineering contracts.
- This is assistant-assisted synthesis, not exhaustive source-text review, human acceptance or product validation. No manifest human-review states were changed.


### Applied validation pilot — ProcureProof supplier evidence passport (2026-12-07)

- Ran the first real-project retrieval pilot against ProcureProof's supplier evidence passport. Inspected the actual README and workflow implementation read-only.
- The initial generated audit pack returned 12 private-book excerpts; manual screening of displayed snippets found zero directly relevant. Strict task-matched retrieval was then implemented and re-run on the same task: it returned two full passages that were manually inspected and directly relevant (About Face locator 388; Strategic Writing for UX locator 81). A private regression gold set and local-index test were added. This is one-task retrieval-precision evidence, not proof of project-outcome improvement.
- Focused lexical probes found adjacent passages on persistent status feedback (*About Face*, PDF extraction locator 388), helpful labels/instructions (*A Web for Everyone*, locator 202), error prevention/recovery (*A Web for Everyone*, locators 99/103, partial-match), and actionable expiry notification (*Strategic Writing for UX*, locator 111; analogy only).
- Static project inspection confirmed existing trust-boundary warnings and identified potential ambiguity between the `Reviewed` action / `accepted` row status, uncomputed validity dates and opaque missing issuer/reference values. No rendered browser, user, assistive-technology or live supplier-data test was performed.
- Expanded the applied retrieval pilot to three real projects: ProcureProof, JanaSetu AI and CrewForge. Corrected strict retrieval returned 2/2 manually judged relevant passages for each task (6/6 total; 4 unique source/locator pairs). CrewForge media routing retrieved directly relevant caption guidance; direct artifact inspection separately identified 720p/1080p and benchmark-figure inconsistencies and a lack of a separate subtitle file/stream. JanaSetu scheme-card code was inspected read-only. Added the private three-project gold set and regression tests. A reconstructed broad non-strict baseline returned 0/32 gold-relevant passages; strict task-matched retrieval returned 6/6 manually judged gold pairs (2/2 per task). The broad baseline is not a frozen source-revision checkout and the gold set is small/non-exhaustive. Added `scripts/evaluate_applied_retrieval.py`, local-only gold cases, README guidance and regression tests. Verdict: promising retrieval-precision evidence on three tasks; causal project/user outcome improvement remains unmeasured. No project product code changed.
