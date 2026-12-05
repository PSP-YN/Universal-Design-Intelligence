# Source Register

Located in the repository root. Text extraction has completed for 24 source documents (19 PDF, 5 EPUB), with 2,445,549 extracted words and 11,288 indexed passages. PDF passages retain extracted page indices; EPUB passages now retain spine-section locators and navigation/body headings where available. The OCR pipeline recovered text from the scanned Don Norman book. This register is an inventory, not a claim that every chapter has been fully reviewed.

| Source | Format | Main use | Review status |
|---|---|---|---|
| The Design of Everyday Things — Donald A. Norman | PDF, 1990 scanned edition | Human-centered design, affordances, feedback, error and user-centered design | OCR extracted and page-index searchable; selected interaction synthesis; older edition |
| Don't Make Me Think, Revisited — Steve Krug | PDF, 2014 | Web usability, scanning, navigation, mobile and testing | TOC and selected interaction synthesis |
| Refactoring UI — Adam Wathan, Steve Schoger | PDF | Visual hierarchy, spacing, typography, color and practical UI craft | Selected visual-craft notes with page-index locators |
| About Face — Alan Cooper et al. | PDF | Interaction design, user goals, mental models and controls | Selected interaction notes with page-index locators |
| A Web for Everyone — Sarah Horton, Whitney Quesenbery | PDF | Inclusive design and accessibility | Selected accessibility notes; current WCAG cross-check pending |
| Designing User Interfaces — bibliographic metadata to verify | PDF | Interface design and patterns | Selected usability notes; bibliographic metadata review pending |
| CSS: The Definitive Guide | PDF | CSS engineering and layout | Selected layout notes; current-spec cross-check pending |
| Learning React | PDF | React engineering | Selected state/rendering notes; current React docs cross-check pending |
| Web Performance in Action | PDF | Performance engineering | Selected loading/rendering notes; current browser metric cross-check pending |
| Designing Data-Intensive Applications — Martin Kleppmann | PDF | Data architecture context | Selected reliability/correctness notes; not a UI-specific source |
| Content Design — Kristina Halvorson / Sarah Richards | EPUB | Content strategy | Selected content-design notes; broad section locator; metadata verification pending |
| Strategic Writing for UX — Torrey Podmajersky | PDF, 2019 | UX content, voice, patterns and measurement | Selected UX-writing notes with page-index locators |
| The Mom Test — Rob Fitzpatrick | PDF | Customer discovery | Selected customer-discovery notes with page-index locators |
| Lean UX — Jeff Gothelf, Josh Seiden | EPUB | Hypothesis-driven product design | Selected hypothesis/learning notes; metadata verification pending |
| Observing the User Experience | PDF | User research methods | Selected observation/usability-testing notes with page-index locators |
| Mapping Experiences — James Kalbach | EPUB | Journey and experience mapping | Selected journey/service-blueprint notes; metadata verification pending |
| Nudge — Richard H. Thaler, Cass R. Sunstein | PDF | Choice architecture; ethical critique required | Selected ethical choice-architecture notes with page-index locators |
| Grid Systems in Graphic Design — Josef Müller-Brockmann | PDF | Grid and composition | Selected grid/composition notes with page-index locators |
| Making and Breaking the Grid — Timothy Samara | EPUB | Layout systems | Selected grid-system notes with section locators; metadata verification pending |
| Thinking with Type — Ellen Lupton | PDF | Typography | Selected typographic hierarchy notes with page-index locators |
| The Elements of Typographic Style — Robert Bringhurst | PDF | Typography reference | Selected spacing/rhythm notes with page-index locators |
| Inclusive Design for a Digital World — Regine M. Gilbert | PDF | Inclusive design | Selected context/inclusion notes; current standards cross-check pending |
| HTML & CSS QuickStart Guide | EPUB | Introductory frontend | Selected semantic HTML/form notes; metadata verification pending |
| Thinking with Types — Sandy Maguire, 2018 | PDF | Haskell type-level programming; not a typography text | Selected specialist-scope note; bibliographic metadata verified from source title/copyright pages |

## Reproducible ingestion
- `scripts/extract_sources.py`: PDF/EPUB text extraction; uses OCR text for the scanned Norman source if available.
- `scripts/build_knowledge_index.py`: chunks extracted text and builds SQLite FTS5 index.
- `scripts/search_knowledge.py`: searches indexed passages and reports source plus page/section locator.

## Evidence policy
For every rule, record exact source, author, edition/year, page/section, synthesis, applicability, confidence, corroborating current standard and a validation method. Do not reproduce substantial copyrighted text. Extracted full text and the SQLite database are local research artifacts and are excluded from version control.
