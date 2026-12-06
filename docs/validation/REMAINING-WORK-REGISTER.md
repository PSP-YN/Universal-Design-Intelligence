# UDI Canonical Remaining-Work Register

Scope: personal, knowledge-first design and creative library. This replaces duplicated roadmap checkbox counting. It excludes a mobile app, SaaS backend, authentication, JARVIS integration and public product launch.

## Core acceptance — owner/local corpus required

| ID | Work | Evidence required | Status |
|---|---|---|---|
| CORE-01 | Review 311 synthesis drafts against source text; record state/reviewer/date | Local source passages and metadata per entry | Blocked pending owner source review |
| CORE-02 | Verify OCR-derived Norman headings and page mapping | Source page images and locator evidence | Blocked pending local source access |
| CORE-03 | Inspect image-heavy Grid Systems and Making and Breaking the Grid examples used by notes | Figure/page review records | Blocked pending local source access |
| CORE-04 | Verify physical-page candidates for A Web for Everyone and flagged PDFs | Page-image checks | Blocked pending local source access |
| CORE-05 | Run owner acceptance tasks UDI-01..05 and record actual evidence | Completed OWNER-ACCEPTANCE-TEST.md | Not run by owner |
| CORE-06 | Resolve exact supplied file revision/printing for Refactoring UI and The Mom Test, or retain explicit provenance exception | Local metadata/front matter and file checksum | Unresolved; external record is not file identity |
| CORE-07 | Audit high-priority claims for attribution, locator precision, applicability, counterexamples, currentness, rights and criteria | Editorial review records | Not fully reviewed |
| CORE-08 | Re-run corpus integrity audit locally and retain dated output | Private PDFs/EPUBs and SQLite | Owner-local validation required |

## Repository work

| ID | Work | Status |
|---|---|---|
| REPO-01 | Add seven dedicated creative-domain playbooks | Implemented in this change; CI pending |
| REPO-02 | Define per-entry evidence review metadata | Implemented in this change; CI pending |
| REPO-03 | Consolidate duplicated tasks into this register | Implemented in this change; CI pending |
| REPO-04 | Add static source-register/synthesis link validator | scripts/audit_library_references.py; local execution and CI wiring still need confirmation | Implemented; execution pending
| REPO-05 | Refresh official-source register with current checks | Pending |

| REPO-06 | Generate and CI-check a review row for every synthesis heading | scripts/build_research_review_manifest.py and SYNTHESIS-REVIEW-MANIFEST.csv | Implemented; 311 rows generated, review states remain not_started |

## Optional tracks
- Screen-reader, keyboard, zoom/reflow and device checks for optional UI components.
- Figma live-file/Variables/Tokens Studio round-trip.
- Paired baseline/UDI trials with at least two real AI tools and human-reviewed scorecards.
- Deployment, domain, indexing, structured data and analytics for a public showcase.
- Virtualized tables and additional integrations only after real requirements and profiling.
- Package publication only with release ownership and support policy.

## Explicitly out of scope
- Building a phone app or requiring phone validation.
- Backend/authentication/SaaS architecture.
- JARVIS integration.
- Publishing private books, extracted text or SQLite corpus.
- Guarantees of good design, conversion, virality or accessibility.

## Exit criteria
Core baseline is complete only when CORE-01..08 have evidence-based dispositions. A blocked item may close only with documented reason, scope limitation and accepted residual risk—not by changing it to passed.
