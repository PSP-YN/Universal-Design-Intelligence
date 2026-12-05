# Living Research Sources

**Research review date:** 2026-12-05. Recheck official documentation before each major release; standards and platform policies change.

## Accessibility
- WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- W3C WCAG overview and version history: https://www.w3.org/WAI/standards-guidelines/wcag/
- WCAG 2.2 covers web content across desktop, mobile and other devices; its criteria are testable and conformance requires a combination of automated testing and human evaluation.
- Default engineering target: WCAG 2.2 AA, subject to product, jurisdiction and contractual requirements. AA is a target, not a certification claim.

## Search and content discovery
- Google Search Essentials: https://developers.google.com/search/docs/essentials
- Google SEO Starter Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Google Search documentation: https://developers.google.com/search/docs
- Google generative AI search guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google AI-generated content guidance: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Schema.org: https://schema.org/docs/documents.html
- Google Search Console: https://search.google.com/search-console/about

### Current Google-specific implications
- Google's own AI search guidance says to continue foundational SEO, create unique and helpful people-first content, and avoid chasing GEO/AEO hacks. It specifically cautions against unnecessary AI text files and artificial content chunking as ranking tricks.
- Google states that scaled AI-generated pages without added user value may violate its scaled content abuse policy. AI-assisted content must be fact-checked and reviewed, including metadata, structured data and image alternatives.
- Technical SEO makes pages eligible to be understood and considered; it does not guarantee indexing, ranking or AI citations.
- Do not treat AEO/GEO as guaranteed independent ranking systems. Optimize clarity, provenance, crawlability and original value; measure actual outcomes where possible.

## Performance
- Core Web Vitals: https://web.dev/articles/vitals
- Core Web Vitals thresholds methodology: https://web.dev/articles/defining-core-web-vitals-thresholds
- Google Search Core Web Vitals: https://developers.google.com/search/docs/appearance/core-web-vitals
- Current good thresholds at the 75th percentile: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1. Segment mobile and desktop where data supports it. Use field data for user experience and lab tools for diagnosis.

## Frontend engineering and QA
- MDN Web Docs: https://developer.mozilla.org/
- React: https://react.dev/learn
- Next.js: https://nextjs.org/docs
- Storybook: https://storybook.js.org/docs
- Playwright: https://playwright.dev/docs/intro
- axe-core: https://github.com/dequelabs/axe-core

## Video and short-form platforms
- YouTube Shorts upload guidance: https://support.google.com/youtube/answer/12779649
- YouTube three-minute Shorts policy: https://support.google.com/youtube/answer/15424877
- Current YouTube guidance permits square or vertical Shorts up to three minutes. Shorts over one minute with an active third-party Content ID claim can be blocked globally. Check current rules and music rights before each release; platform policies can change.

## Evidence policy
For every important rule, record:
- Claim and recommended action
- Primary source URL and exact section
- Publication/update date and date checked
- Applicable browser, framework, search engine or platform
- Confidence: standard / official guidance / research finding / practitioner heuristic / hypothesis
- Observable acceptance criterion and test method
- Limitations, jurisdiction and exceptions

## Research queue
- Current CSS, HTML, browser and framework behavior
- Design token interoperability and governance
- Current image, font and media optimization
- AI search visibility measurement across providers
- Consent-aware analytics and Indian/target-market privacy obligations
- Motion and 3D without accessibility/performance regressions
- Video platform policies, captions, rights and recommendation analytics
