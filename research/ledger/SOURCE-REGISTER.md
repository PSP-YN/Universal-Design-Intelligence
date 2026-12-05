# Source Register

Located in the repository root. Text extraction has completed for 24 source documents (19 PDF, 5 EPUB), with 2,445,549 extracted words and 11,288 indexed passages. PDF passages retain extracted page indices; EPUB passages now retain spine-section locators and navigation/body headings where available. The OCR pipeline recovered text from the scanned Don Norman book. This register is an inventory, not a claim that every chapter has been fully reviewed.

| Source | Format | Main use | Review status |
|---|---|---|---|
| The Design of Everyday Things — Donald A. Norman | PDF, 1990 scanned edition | Human-centered design, affordances, feedback, error and user-centered design | OCR extracted and page-index searchable; selected interaction synthesis; older edition |
| Don't Make Me Think, Revisited — Steve Krug | PDF, 2014 | Web usability, scanning, navigation, mobile and testing | TOC and selected interaction synthesis |
| Refactoring UI — Adam Wathan, Steve Schoger | PDF | Visual hierarchy, spacing, typography, color and practical UI craft | Selected visual-craft notes with page-index locators |
| About Face — Alan Cooper et al. | PDF | Interaction design, user goals, mental models and controls | Selected interaction notes with page-index locators |
| A Web for Everyone: Designing Accessible User Experiences — Sarah Horton and Whitney Quesenbery | PDF, 2013 | Inclusive design and accessibility | Copyright/ISBN confirmed from source front matter; selected accessibility notes; current WCAG cross-check pending |
| Designing User Interfaces: Exploring User Interfaces, UI Elements, Design Prototypes and the Figma UI Design Tool — Dario Calonaci | PDF, first edition 2021, BPB Publications | Interface design and patterns | Title, author, edition, year, publisher and ISBN confirmed from source front matter; selected usability notes |
| CSS: The Definitive Guide: Web Layout and Presentation — Eric A. Meyer and Estelle Weyl | PDF, fifth edition 2023, O’Reilly Media | CSS engineering and layout | Edition/year/authors confirmed from source front matter; selected layout notes; current-spec cross-check pending |
| Learning React — Alex Banks and Eve Porcello | PDF, second edition 2020, O’Reilly Media | React engineering | Edition/year/authors confirmed from source metadata/front matter; selected state/rendering notes; current React docs cross-check pending |
| Web Performance in Action: Building Fast Web Pages — Jeremy L. Wagner | PDF, 2017, Manning Publications | Performance engineering | Author/year/publisher/ISBN confirmed from source front matter; selected loading/rendering notes; current browser metric cross-check pending |
| Designing Data-Intensive Applications — Martin Kleppmann | PDF | Data architecture context | Selected reliability/correctness notes; not a UI-specific source |
| Content Design — Sarah Richards | EPUB, 2017, Content Design London | Content strategy | Author/year/publisher/ISBN confirmed from EPUB copyright page; selected content-design notes; broad section locator |
| Strategic Writing for UX — Torrey Podmajersky | PDF, 2019 | UX content, voice, patterns and measurement | Selected UX-writing notes with page-index locators |
| The Mom Test — Rob Fitzpatrick | PDF | Customer discovery | Selected customer-discovery notes with page-index locators |
| Lean UX — Jeff Gothelf and Josh Seiden | EPUB, third edition 2021, O’Reilly Media | Hypothesis-driven product design | Edition/year/authors/publisher/ISBN confirmed from EPUB copyright page; selected hypothesis/learning notes |
| Observing the User Experience: A Practitioner’s Guide to User Research — Elizabeth Goodman, Mike Kuniavsky and Andrea Moed | PDF, second edition 2012, Morgan Kaufmann/Elsevier | User research methods | Edition/year/authors/publisher confirmed from source front matter; selected observation/usability-testing notes |
| Mapping Experiences — James Kalbach | EPUB, third edition 2026, O’Reilly Media | Journey and experience mapping | Edition/year/author/publisher confirmed from EPUB title/copyright page; selected journey/service-blueprint notes |
| Nudge — Richard H. Thaler, Cass R. Sunstein | PDF | Choice architecture; ethical critique required | Selected ethical choice-architecture notes with page-index locators |
| Grid Systems in Graphic Design — Josef Müller-Brockmann | PDF | Grid and composition | Selected grid/composition notes with page-index locators |
| Making and Breaking the Grid: A Graphic Design Layout Workshop — Timothy Samara | EPUB, third edition 2023, Quarto Publishing Group USA | Layout systems | Edition/year/author/publisher/ISBN confirmed from EPUB copyright page; selected grid-system notes |
| Thinking with Type — Ellen Lupton | PDF | Typography | Selected typographic hierarchy notes with page-index locators |
| The Elements of Typographic Style — Robert Bringhurst | PDF | Typography reference | Selected spacing/rhythm notes with page-index locators |
| Inclusive Design for a Digital World — Regine M. Gilbert | PDF | Inclusive design | Selected context/inclusion notes; current standards cross-check pending |
| HTML & CSS QuickStart Guide — David DuRocher | EPUB, first edition 2021, ClydeBank Media | Introductory frontend | Author/edition/year/publisher/ISBN confirmed from EPUB copyright page; selected semantic HTML/form notes |
| Thinking with Types — Sandy Maguire, 2018 | PDF | Haskell type-level programming; not a typography text | Selected specialist-scope note; bibliographic metadata verified from source title/copyright pages |

## Reproducible ingestion
- `scripts/extract_sources.py`: PDF/EPUB text extraction; uses OCR text for the scanned Norman source if available.
- `scripts/build_knowledge_index.py`: chunks extracted text and builds SQLite FTS5 index.
- `scripts/search_knowledge.py`: searches indexed passages and reports source plus page/section locator.

## Evidence policy
For every rule, record exact source, author, edition/year, page/section, synthesis, applicability, confidence, corroborating current standard and a validation method. Do not reproduce substantial copyrighted text. Extracted full text and the SQLite database are local research artifacts and are excluded from version control.
