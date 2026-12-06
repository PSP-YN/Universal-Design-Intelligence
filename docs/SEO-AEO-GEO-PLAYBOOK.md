# SEO, AEO and GEO quality playbook

The objective is to make genuinely useful product content crawlable, understandable and verifiable. SEO/AEO/GEO tactics do not guarantee ranking, indexing, rich results or AI citations.

## Technical crawlability

- Return useful server-rendered HTML for primary page content.
- Use unique, descriptive titles and meta descriptions.
- Set one canonical URL per indexable page and avoid accidental duplicate routes.
- Keep robots rules, sitemap entries and canonical hosts aligned.
- Use descriptive headings, internal links and meaningful anchor text.
- Give informative images useful alt text; decorative images should have empty alt text.
- Keep redirects, status codes, pagination and locale handling intentional.
- Validate deployed pages, not only source files or development builds.

Run the limited offline audit:

```bash
python3 scripts/udi_seo_audit.py path/to/exported-html --require-social
```

It checks basic HTML metadata, headings, image alt attributes, links and JSON-LD JSON syntax. It does not verify remote schema vocabularies, crawl/index status, ranking or content usefulness.

## Structured data

Use only schema types and properties that accurately describe visible page content. Keep structured data synchronized with the canonical URL, organization identity, product facts and dates. Validate with the official [Schema.org vocabulary](https://schema.org/) and Google's [Rich Results Test](https://search.google.com/test/rich-results) where applicable. A syntactically valid JSON-LD block may still be semantically invalid or ineligible for a rich result.

## Content quality

For each page, document:
- Audience and query/task intent
- The question the page answers
- First-hand evidence, sources and last-reviewed date
- Author/reviewer accountability where appropriate
- Limitations, eligibility, version and geographic context
- A useful next action that does not mislead

Do not generate large volumes of near-duplicate pages. Do not invent testimonials, metrics, expert credentials, product capabilities or citations. Correctness and user value outrank keyword density.

## Answer and generative discovery

Write clear definitions, direct answers, descriptive section headings and source-backed claims. Keep facts current and make ownership/date context visible. This improves clarity for humans and machine readers but does not guarantee inclusion in AI answers.

## Deployed validation

After a real domain is configured, validate canonical URLs, robots, sitemap, structured data, mobile rendering, redirects and indexability with the relevant official webmaster tools. The starter's `example.com` fallback is a placeholder and must be replaced before deployment.
