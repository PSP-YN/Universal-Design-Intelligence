# Supplied Source Provenance Exceptions

**Review date:** 2026-12-06

This record documents unresolved edition identity for two supplied local PDFs. The private local-only file local/source-provenance.json stores SHA-256 hashes, exact local filenames and full file metadata. It is ignored by Git and must not be published with source files.

## Refactoring UI — Adam Wathan and Steve Schoger

- Supplied PDF: 218 pages; 504 × 648 pt page size; 11,401,803 bytes.
- PDF producer: Prince 12.2.1.
- Embedded title, author and creation-date metadata: absent.
- The contents structure matches the nine-section synthesis outline.
- No ISBN, explicit edition/revision marker, publication date or usable publisher/copyright imprint was found in the supplied PDF text layer. The first two PDF pages yielded no text.
- **Disposition:** exact digital release/revision remains unverified. The existing synthesis is retained as a useful draft, but edition-specific claims and page references remain provisional.

## The Mom Test — Rob Fitzpatrick

- Supplied PDF: 122 pages; A4 page size; 880,335 bytes.
- Embedded title and author metadata identify The Mom Test and Rob Fitzpatrick.
- PDF producer: Calibre 2.85.1.
- Embedded creation/modification timestamps: 2017-05-14 and 2017-05-15 (IST). These are PDF conversion/metadata timestamps and do not establish the source publication date or edition.
- No ISBN or explicit edition/printing statement was found in the supplied PDF text layer.
- **Disposition:** title/author identity is supported, but exact digital edition/printing remains unverified. The chapter notes are retained as a draft; edition-specific claims and page references remain provisional.

## Provenance and rights boundary

- File metadata and a SHA-256 checksum identify the exact local bytes; they do not prove publisher provenance, license, ownership or authorization to redistribute.
- The original PDFs, extracted book text and local checksum manifest remain private and excluded from Git.
- Do not describe either source as an exact edition until an authoritative imprint/ISBN or user-confirmed provenance is available.
- This is a documented provenance exception, not a claim that either source is defective or unusable.

## Follow-up

If exact edition identity becomes important, compare the local file against a user-confirmed publisher download or a physical copy's title/copyright page. Until then, cite stable section headings where possible and flag page-number uncertainty.
