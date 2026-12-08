# Research Review Metadata Schema

This schema separates synthesis drafting from evidence acceptance. A note may be complete as a draft while remaining unverified against its source.

| Field | Values / format | Meaning |
|---|---|---|
| entry_id | stable slug | One chapter/major-section synthesis |
| source_id | exact source title or stable ID | Source work |
| synthesis_path | repository-relative path | Draft location |
| locator_type | pdf_physical_page, printed_page, epub_spine, ocr_page, stable_web, unknown | Locator semantics |
| locator | string | Recorded locator |
| evidence_span | concise description | Passage/figure/page checked; do not copy long excerpts |
| source_text_review | not_started, text_checked, verified, blocked | Human review state |
| figure_review | not_applicable, not_started, visually_checked, blocked | Visual review state |
| claim_review | not_started, pass, revise, blocked | Attribution and interpretation review |
| reviewer | human reviewer identifier | Person who checked it |
| reviewed_on | ISO date or blank | Actual review date |
| confidence | high, medium, low, unknown | Confidence in synthesis |
| exceptions | list | OCR ambiguity, missing front matter, etc. |
| follow_up | list | Concrete next action |

## State rules
- verified requires an actual source check plus reviewer and date.
- text_checked means text was inspected; relevant figures may remain unchecked.
- blocked requires an explanation and follow-up.
- Blank reviewer/date never means verified.
- External bibliographic identity does not prove local-file identity.
- A TOC heading is not evidence that chapter claims were checked.
- figure_review may be not_applicable only when no figure-dependent claim is made and no visual example is needed.

## Example JSON record
```json
{
  "entry_id": "source-chapter-01",
  "source_id": "Exact title from source register",
  "synthesis_path": "research/notes/EXAMPLE-CHAPTER-SYNTHESIS.md",
  "locator_type": "pdf_physical_page",
  "locator": "PDF pp. 31-38",
  "evidence_span": "Opening argument and supporting example",
  "source_text_review": "text_checked",
  "figure_review": "not_applicable",
  "claim_review": "not_started",
  "reviewer": "",
  "reviewed_on": "",
  "confidence": "medium",
  "exceptions": [],
  "follow_up": ["Check printed-page mapping"]
}
```

Report counts by state and locator type, not one binary completion number. Publish no private source excerpts or local paths.


## Generated review manifest

The generated 311-row manifest mirrors this schema, including the evidence_span field. Empty evidence spans and not_started states are intentional until a reviewer checks the underlying source. Run python3 scripts/build_research_review_manifest.py --check to confirm the manifest still matches the current synthesis headings.


## Locator population and safe regeneration

The manifest generator now joins synthesis headings to the local chapter-locator register and populates locator_type and locator when a unique heading match exists. It uses exact normalized title matches first and only accepts a unique very-close match. Unmatched headings remain unknown with an empty locator; ambiguous matches are not guessed.

evidence_span describes the locator's provenance and explicitly says when passage/claim review remains open. A page-image-checked chapter opener is not treated as evidence that the chapter synthesis has been reviewed.

Regeneration preserves existing per-entry review states, reviewer, date, confidence, exceptions and follow-up by stable entry_id. It must not reset completed human review work when the locator register or synthesis headings are updated.
