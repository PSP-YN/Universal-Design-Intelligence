# 24-Book Research Coverage Index

This index records where each source contributes to UDI's current source-specific notes and operational principles. “Selected synthesis” means targeted passages and original synthesis with locators; it does not mean every chapter has been read or summarized exhaustively.

## Source-to-note coverage

| # | Book | Primary note(s) | Evidence scope |
|---:|---|---|---|
| 1 | The Design of Everyday Things — Donald A. Norman | INTERACTION-CHAPTER-NOTES.md; OPERATIONAL-DESIGN-PRINCIPLES.md | Affordances, signifiers, mapping, feedback, error and mental models; selected interaction evidence |
| 2 | Don't Make Me Think, Revisited — Steve Krug | INTERACTION-CHAPTER-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Scanning, navigation, conventions and practical usability testing |
| 3 | Refactoring UI — Adam Wathan and Steve Schoger | REFRACTORING-UI-CHAPTER-NOTES.md; VISUAL-CRAFT-CHAPTER-NOTES.md | Visual hierarchy, spacing, typography, color and interface craft; external 2019 publication record located; edition number and local-file match remain unverified |
| 4 | About Face — Alan Cooper et al. | INTERACTION-CHAPTER-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Goal-directed interaction, controls, error recovery and user mental models |
| 5 | A Web for Everyone — Sarah Horton and Whitney Quesenbery | ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Semantic structure, headings, labels, keyboard focus and inclusive design |
| 6 | Designing User Interfaces — Dario Calonaci | INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md; PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md | Pattern libraries, interface states and prototyping; selected Figma workflow evidence |
| 7 | CSS: The Definitive Guide — Eric A. Meyer and Estelle Weyl | FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md; CURRENT-CSS-STANDARDS-CROSSCHECK.md | Grid/Flexbox, source order, cascade and current CSS layout cross-check |
| 8 | Learning React — Alex Banks and Eve Porcello | FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md; CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md | Components, Hooks, Effects and cleanup; React 19 guidance supersedes older examples |
| 9 | Web Performance in Action — Jeremy L. Wagner | ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md; CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md | Loading/rendering fundamentals and current Core Web Vitals cross-check |
| 10 | Designing Data-Intensive Applications — Martin Kleppmann | PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md; OPERATIONAL-DESIGN-PRINCIPLES.md | Reliability, consistency and system correctness; specialist engineering context, not visual-design authority |
| 11 | Content Design — Sarah Richards | RESEARCH-AND-CONTENT-CHAPTER-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Content hierarchy, headings, vocabulary and task-focused content |
| 12 | Strategic Writing for UX — Torrey Podmajersky | RESEARCH-AND-CONTENT-CHAPTER-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Voice, UX-writing patterns, interface states and measurement |
| 13 | The Mom Test — Rob Fitzpatrick | THE-MOM-TEST-CHAPTER-NOTES.md; PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md | Customer conversations and evidence quality; external 2013 Robfitz Ltd record and ISBN 9781492180746 located; local-file match remains unverified |
| 14 | Lean UX — Jeff Gothelf and Josh Seiden | RESEARCH-AND-CONTENT-CHAPTER-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Hypotheses, feedback loops, iterative learning and research |
| 15 | Observing the User Experience — Elizabeth Goodman, Mike Kuniavsky and Andrea Moed | USER-RESEARCH-METHODS-CHAPTER-NOTES.md; RESEARCH-AND-CONTENT-CHAPTER-NOTES.md | Contextual observation, usability testing, mobile research and research reporting |
| 16 | Mapping Experiences — James Kalbach | RESEARCH-AND-CONTENT-CHAPTER-NOTES.md; OPERATIONAL-DESIGN-PRINCIPLES.md | Journey maps, experience maps and service-blueprint reasoning |
| 17 | Nudge: The Final Edition — Richard H. Thaler and Cass R. Sunstein | PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md; OPERATIONAL-DESIGN-PRINCIPLES.md | Choice architecture and ethical limits; avoid manipulative application |
| 18 | Grid Systems in Graphic Design — Josef Müller-Brockmann | VISUAL-CRAFT-CHAPTER-NOTES.md; TYPE-AND-GRID-DETAIL-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Grid construction, content-led alignment and compositional structure |
| 19 | Making and Breaking the Grid — Timothy Samara | TYPE-AND-GRID-DETAIL-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Modular grids and deliberate, reasoned departures from grid structure |
| 20 | Thinking with Type — Ellen Lupton | VISUAL-CRAFT-CHAPTER-NOTES.md; TYPE-AND-GRID-DETAIL-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Typographic hierarchy, spacing, rhythm and editorial structure |
| 21 | The Elements of Typographic Style — Robert Bringhurst | TYPE-AND-GRID-DETAIL-NOTES.md; VISUAL-CRAFT-CHAPTER-NOTES.md | Typographic spacing, rhythm and legibility |
| 22 | Inclusive Design for a Digital World — Reginé M. Gilbert | ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md; RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md | Inclusive design context, accessibility and navigability |
| 23 | HTML & CSS QuickStart Guide — David DuRocher | FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md; ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md | Semantic HTML, forms, native validation and responsive sizing |
| 24 | Thinking with Types: Type-Level Programming in Haskell — Sandy Maguire | PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md; OPERATIONAL-DESIGN-PRINCIPLES.md | Haskell type-level programming and correctness; explicitly not a typography source |

## Shared cross-source guidance

- OPERATIONAL-DESIGN-PRINCIPLES.md contains the 34-rule operational catalogue and source-coverage matrix.
- CURRENT-ACCESSIBILITY, CURRENT-CSS and CURRENT-FRONTEND cross-checks separate durable book principles from changing standards, APIs and browser behavior.
- The private local corpus remains the source for targeted retrieval and locators. The public repository contains selected notes, not private book files or a full-text copy.

## Chapter locator register

- The private local corpus has a reproducible chapter/section locator report at [CHAPTER-LOCATOR-REGISTER.md](CHAPTER-LOCATOR-REGISTER.md), generated by `scripts/audit_source_corpus.py`.
- The register currently inventories 24 indexed sources, 2,445,549 extracted words, 11,288 passages and source TOC/heading locator candidates. It distinguishes printed-page, PDF physical-page, EPUB-section and OCR locator types.
- A locator inventory is not a chapter synthesis. The existing source notes remain selected synthesis, and every chapter must be read, summarized in original language, and checked against its source before it can be marked reviewed.
- Source identity and exact-edition limits are recorded separately in [SOURCE-IDENTITY-AND-EDITION-AUDIT.md](SOURCE-IDENTITY-AND-EDITION-AUDIT.md).

## Coverage status

- All 24 source identities are represented in the operational catalogue and at least one selected synthesis/domain note.
- Targeted chapter-level notes now exist for interaction, visual craft, user research, interface patterns/prototyping, frontend foundations, typography/grid, accessibility/content and product discovery.
- This is not exhaustive chapter-by-chapter coverage. Remaining work is to expand selected notes where a task or source requires deeper evidence, and to retain current-specification checks for technical claims.


## New cross-source applied pattern synthesis

- [Interaction states, feedback and recovery patterns](INTERACTION-STATE-AND-RECOVERY-PATTERNS.md) translates selected interaction, usability, accessibility and HTML form evidence into a practical state model, form-recovery guidance, loading/empty/error distinctions, destructive-action safeguards and a validation matrix. It is a cross-source applied reference, not a new claim of exhaustive chapter coverage.
