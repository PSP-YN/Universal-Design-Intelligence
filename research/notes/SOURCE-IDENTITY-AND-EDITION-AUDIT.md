# Source Identity and Edition Audit

This audit distinguishes **work identity**, **bibliographic edition**, and **the exact digital file supplied**. These are separate claims. A title match or table of contents can identify a work without proving a specific printing, revision, or licensed digital edition.

## Findings requiring explicit treatment

| Work | What the local file establishes | What remains unknown | Accepted catalog status |
|---|---|---|---|
| *Refactoring UI* — Adam Wathan and Steve Schoger | The supplied 218-page PDF has a table of contents matching the known work's nine major sections: Starting from Scratch; Hierarchy is Everything; Layout and Spacing; Designing Text; Working with Color; Creating Depth; Working with Images; Finishing Touches; Leveling Up. The source's body begins with the feature-first design discussion. The source's author attribution is consistent with the work. | The PDF has no usable title/copyright page or reliable embedded title/author metadata. The exact revision, edition label, export date, and local-file match to a publisher-issued digital copy cannot be proven from the supplied file. | **Work identity: high confidence. Exact edition/file provenance: unverified.** Cite printed TOC pages and local PDF page locators separately. Do not invent an edition number. |
| *The Mom Test* — Rob Fitzpatrick | PDF metadata identifies the title and author. The 122-page file contains the recognizable eight-chapter sequence, beginning with “The Mom Test” and ending with “Running the Process”; chapter starts were verified at PDF physical pages 7, 23, 40, 55, 62, 74, 89 and 98. Its prose and structure are consistent with the named work. | The supplied PDF lacks a usable title/copyright page. Its 122-page pagination does not establish that it is the 136-page bibliographic issue recorded by one Google Books entry. The Calibre conversion timestamp is not proof of original publication or edition. | **Work identity: high confidence. Exact edition/printing/file provenance: unverified.** Keep the bibliographic record separate from the supplied file. Do not claim the ISBN belongs to this exact PDF. |

## Verified source identity from local front matter

The other sources are catalogued using their local front matter, PDF metadata, EPUB copyright page, or source title page as recorded in `research/ledger/SOURCE-REGISTER.md`. For older or scanned works, OCR-only title and chapter evidence remains subject to visual verification. A newer external bibliographic record does not silently replace the edition actually supplied.

## Evidence policy

- Preserve the exact local filename and SHA-256 when recording a source-file identity.
- Keep printed-page numbers, PDF physical page indices, EPUB spine paths, and OCR page indices as distinct locator types.
- If a file lacks an edition statement, record **edition not established** rather than infer one from page count or file metadata.
- Never upload the private source books, extracted full text, or local SQLite index to GitHub.
- Public notes contain original synthesis and short source references, not book chapter reproductions.
