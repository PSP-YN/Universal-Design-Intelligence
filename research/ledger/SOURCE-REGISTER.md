# Source Register

Located in the repository root. Text extraction has completed for 24 source documents (19 PDF, 5 EPUB), with 2,445,549 extracted words and 11,288 indexed passages. PDF passages retain extracted page indices; EPUB passages now retain spine-section locators and navigation/body headings where available. The OCR pipeline recovered text from the scanned Don Norman book. This register is an inventory, not a claim that every chapter has been fully reviewed.

| Source | Format | Main use | Review status |
|---|---|---|---|
| The Design of Everyday Things — Donald A. Norman | PDF, 1990 scanned edition | Human-centered design, affordances, feedback, error and user-centered design | Source edition identified; OCR extracted and page-index searchable; selected interaction synthesis; older edition |
| Don't Make Me Think, Revisited — Steve Krug | PDF, third edition 2014 | Web usability, scanning, navigation, mobile and testing | Edition/year/author/ISBN confirmed from PDF metadata/front matter; selected interaction synthesis |
| Refactoring UI — Adam Wathan and Steve Schoger | PDF | Visual hierarchy, spacing, typography, color and practical UI craft | Authors confirmed; publication/edition metadata not present in extracted front matter; selected visual-craft notes |
| About Face: The Essentials of Interaction Design — Alan Cooper, Robert Reimann, David Cronin and Christopher Noessel | PDF, fourth edition 2014, John Wiley & Sons | Interaction design, user goals, mental models and controls | Edition/year/authors/publisher/ISBN confirmed from source front matter; selected interaction notes |
| A Web for Everyone: Designing Accessible User Experiences — Sarah Horton and Whitney Quesenbery | PDF, 2013 | Inclusive design and accessibility | Copyright/ISBN confirmed from source front matter; selected accessibility notes; current WCAG cross-check pending |
| Designing User Interfaces: Exploring User Interfaces, UI Elements, Design Prototypes and the Figma UI Design Tool — Dario Calonaci | PDF, first edition 2021, BPB Publications | Interface design and patterns | Title, author, edition, year, publisher and ISBN confirmed from source front matter; selected usability notes |
| CSS: The Definitive Guide: Web Layout and Presentation — Eric A. Meyer and Estelle Weyl | PDF, fifth edition 2023, O’Reilly Media | CSS engineering and layout | Edition/year/authors confirmed from source front matter; selected layout notes; current-spec cross-check pending |
| Learning React — Alex Banks and Eve Porcello | PDF, second edition 2020, O’Reilly Media | React engineering | Edition/year/authors confirmed from source metadata/front matter; selected state/rendering notes; current React docs cross-check pending |
| Web Performance in Action: Building Fast Web Pages — Jeremy L. Wagner | PDF, 2017, Manning Publications | Performance engineering | Author/year/publisher/ISBN confirmed from source front matter; selected loading/rendering notes; current browser metric cross-check pending |
| Designing Data-Intensive Applications — Martin Kleppmann | PDF, first edition 2017, O’Reilly Media | Data architecture context | Edition/year/author/publisher/ISBN confirmed from source front matter; selected reliability/correctness notes; not a UI-specific source |
| Content Design — Sarah Richards | EPUB, 2017, Content Design London | Content strategy | Author/year/publisher/ISBN confirmed from EPUB copyright page; selected content-design notes; broad section locator |
| Strategic Writing for UX: Drive Engagement, Conversion, and Retention with Every Word — Torrey Podmajersky | PDF, first edition 2019, O’Reilly Media | UX content, voice, patterns and measurement | Edition/year/author/publisher/ISBN confirmed from source front matter; selected UX-writing notes |
| The Mom Test — Rob Fitzpatrick | PDF | Customer discovery | Author/title confirmed from PDF metadata; publication/edition metadata not confirmed from supplied file; selected customer-discovery notes |
| Lean UX — Jeff Gothelf and Josh Seiden | EPUB, third edition 2021, O’Reilly Media | Hypothesis-driven product design | Edition/year/authors/publisher/ISBN confirmed from EPUB copyright page; selected hypothesis/learning notes |
| Observing the User Experience: A Practitioner’s Guide to User Research — Elizabeth Goodman, Mike Kuniavsky and Andrea Moed | PDF, second edition 2012, Morgan Kaufmann/Elsevier | User research methods | Edition/year/authors/publisher confirmed from source front matter; selected observation/usability-testing notes |
| Mapping Experiences — James Kalbach | EPUB, third edition 2026, O’Reilly Media | Journey and experience mapping | Edition/year/author/publisher confirmed from EPUB title/copyright page; selected journey/service-blueprint notes |
| Nudge: The Final Edition — Richard H. Thaler and Cass R. Sunstein | PDF, updated final edition 2021, Penguin Books | Choice architecture; ethical critique required | Edition/year/authors/publisher confirmed from source front matter; selected ethical choice-architecture notes |
| Grid Systems in Graphic Design — Josef Müller-Brockmann | PDF, 1981 English-language publication, Arthur Niggli Ltd. | Grid and composition | Copyright/year/publisher/ISBN confirmed from source front matter; selected grid/composition notes |
| Making and Breaking the Grid: A Graphic Design Layout Workshop — Timothy Samara | EPUB, third edition 2023, Quarto Publishing Group USA | Layout systems | Edition/year/author/publisher/ISBN confirmed from EPUB copyright page; selected grid-system notes |
| Thinking with Type: A Critical Guide for Designers, Writers, Editors, and Students — Ellen Lupton | PDF, second revised and expanded edition 2010, Princeton Architectural Press | Typography | Edition/year/author/publisher/ISBN confirmed from source front matter; selected typographic hierarchy notes |
| The Elements of Typographic Style — Robert Bringhurst | PDF, third edition 2004 (copyright history also lists 1992/1996), Hartley & Marks | Typography reference | Edition/year/author/publisher/ISBN confirmed from source front matter; selected spacing/rhythm notes |
| Inclusive Design for a Digital World: Designing with Accessibility in Mind — Reginé M. Gilbert | PDF, second edition 2025, Apress/Springer Nature | Inclusive design | Edition/year/author/publisher/ISBN confirmed from source front matter; selected context/inclusion notes; current standards cross-check pending |
| HTML & CSS QuickStart Guide — David DuRocher | EPUB, first edition 2021, ClydeBank Media | Introductory frontend | Author/edition/year/publisher/ISBN confirmed from EPUB copyright page; selected semantic HTML/form notes |
| Thinking with Types: Type-Level Programming in Haskell — Sandy Maguire | PDF, first edition 2018 | Haskell type-level programming; not a typography text | Author/year/first edition confirmed from source copyright page; specialist-scope note |

## Reproducible ingestion
- `scripts/extract_sources.py`: PDF/EPUB text extraction; uses OCR text for the scanned Norman source if available.
- `scripts/build_knowledge_index.py`: chunks extracted text and builds SQLite FTS5 index.
- `scripts/search_knowledge.py`: searches indexed passages and reports source plus page/section locator.

## Evidence policy
For every rule, record exact source, author, edition/year, page/section, synthesis, applicability, confidence, corroborating current standard and a validation method. Do not reproduce substantial copyrighted text. Extracted full text and the SQLite database are local research artifacts and are excluded from version control.
